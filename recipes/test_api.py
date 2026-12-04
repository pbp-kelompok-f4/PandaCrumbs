from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Bookmark, Recipe


class RecipeWriteAPITests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_user('chef', password='test-pass')
        cls.other = get_user_model().objects.create_user('reader', password='test-pass')
        cls.recipe = Recipe.objects.create(author=cls.owner, title='Rice', ingredients='Rice\nEgg', steps='Cook', portions=2, minutes=10)

    def payload(self, **changes):
        return dict(title='Soup', ingredients='Carrot 100g', steps='Boil water\nAdd carrot', portions=2, minutes=15, image_url='', **changes)

    def test_session_login_create_ignores_forged_author_and_is_visible_on_web(self):
        login = self.client.post('/auth/login/', {'username': 'chef', 'password': 'test-pass'}, content_type='application/json')
        self.assertEqual(login.status_code, 200)
        response = self.client.post('/recipes/api/', self.payload(author=self.other.pk, is_saved=True), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        data = response.json()
        recipe = Recipe.objects.get(pk=data['id'])
        self.assertEqual(recipe.author, self.owner)
        self.assertFalse(data['is_saved'])
        self.assertTrue(data['is_owner'])
        self.assertContains(self.client.get(f'/recipes/{recipe.pk}/'), 'Carrot 100g')
        self.assertEqual(self.client.get(f'/api/recipes/{recipe.pk}/').json(), data)

    def test_guests_can_read_but_cannot_write_or_bookmark(self):
        for base in ('/recipes/api/', '/api/recipes/'):
            self.assertEqual(self.client.get(base).status_code, 200)
            self.assertFalse(self.client.get(f'{base}{self.recipe.pk}/').json()['is_owner'])
            for method, path in [('post', base), ('patch', f'{base}{self.recipe.pk}/'), ('delete', f'{base}{self.recipe.pk}/'), ('post', f'{base}{self.recipe.pk}/bookmark/')]:
                with self.subTest(method=method, path=path):
                    self.assertEqual(getattr(self.client, method)(path, {}, content_type='application/json').status_code, 403)

    def test_other_user_cannot_edit_delete_or_transfer_ownership(self):
        self.client.force_login(self.other)
        for base in ('/recipes/api/', '/api/recipes/'):
            for method in ('put', 'patch', 'delete'):
                response = getattr(self.client, method)(f'{base}{self.recipe.pk}/', self.payload(author=self.other.pk), content_type='application/json')
                self.assertEqual(response.status_code, 403)
        self.recipe.refresh_from_db()
        self.assertEqual(self.recipe.title, 'Rice')
        self.assertEqual(self.recipe.author, self.owner)

    def test_owner_can_update_and_delete_through_both_route_forms(self):
        self.client.force_login(self.owner)
        for base in ('/recipes/api/', '/api/recipes/'):
            created = self.client.post(base, self.payload(), content_type='application/json')
            self.assertEqual(created.status_code, 201)
            pk = created.json()['id']
            response = self.client.patch(f'{base}{pk}/', {'title': 'New soup', 'author': self.other.pk}, content_type='application/json')
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()['title'], 'New soup')
            self.assertEqual(response.json()['author'], self.owner.pk)
            self.assertEqual(self.client.delete(f'{base}{pk}/').status_code, 204)
            self.assertFalse(Recipe.objects.filter(pk=pk).exists())
            self.assertEqual(self.client.get(f'{base}{pk}/').status_code, 404)

    def test_invalid_values_are_rejected_without_changing_recipe(self):
        self.client.force_login(self.owner)
        for values in ({'title': ' '}, {'title': 'x' * 121}, {'ingredients': ' '}, {'steps': ''}, {'portions': 0}, {'portions': 32768}, {'minutes': -1}, {'minutes': 'abc'}, {'image_url': 'javascript:alert(1)'}):
            with self.subTest(values=values):
                response = self.client.patch(f'/recipes/api/{self.recipe.pk}/', values, content_type='application/json')
                self.assertEqual(response.status_code, 400)
        self.recipe.refresh_from_db()
        self.assertEqual(self.recipe.title, 'Rice')
        self.assertEqual(self.recipe.portions, 2)

    def test_bookmarks_are_private_idempotent_and_survive_retry(self):
        self.client.force_login(self.other)
        for base in ('/recipes/api/', '/api/recipes/'):
            path = f'{base}{self.recipe.pk}/bookmark/'
            for _ in range(2):
                response = self.client.post(path, {'saved': True, 'user': self.owner.pk}, content_type='application/json')
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.json()['is_saved'])
            self.assertEqual(Bookmark.objects.filter(recipe=self.recipe, user=self.other).count(), 1)
            self.assertFalse(Bookmark.objects.filter(user=self.owner).exists())
            self.assertEqual(len(self.client.get('/recipes/api/?tab=saved').json()), 1)
            for _ in range(2):
                response = self.client.post(path, {'saved': False}, content_type='application/json')
                self.assertEqual(response.status_code, 200)
                self.assertFalse(response.json()['is_saved'])
            self.assertEqual(self.client.get('/recipes/api/?tab=saved').json(), [])
            for data in ({}, {'saved': 'nonsense'}):
                self.assertEqual(self.client.post(path, data, content_type='application/json').status_code, 400)
        self.assertEqual(self.client.post('/recipes/api/99999/bookmark/', {'saved': True}, content_type='application/json').status_code, 404)

    def test_image_url_roundtrip_and_read_fallback(self):
        self.client.force_login(self.owner)
        self.recipe.demo_image = 'recipeDesign-imgImage1.png'
        self.recipe.save()
        response = self.client.patch(f'/recipes/api/{self.recipe.pk}/', {'image_url': 'https://example.com/soup.png'}, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['image_url'], 'https://example.com/soup.png')
        response = self.client.patch(f'/recipes/api/{self.recipe.pk}/', {'image_url': ''}, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['image_url'].endswith('/static/main/images/recipeDesign-imgImage1.png'))
        self.recipe.refresh_from_db()
        self.assertEqual(self.recipe.image_url, '')

    def test_expired_session_exposes_language_independent_error_code(self):
        response = self.client.post('/recipes/api/', self.payload(), content_type='application/json')
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json().get('code'), 'not_authenticated')
