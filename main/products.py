"""Open Food Facts lookup, cache, and request throttling."""

import hashlib
import json

import requests
from django.conf import settings
from django.core.cache import cache

SEARCH_URL = "https://search.openfoodfacts.org/search"
CACHE_SECONDS = 3600
SEARCH_INTERVAL_SECONDS = 7
SEARCH_TIMEOUT = (5, 20)


class ProductSearchError(Exception):
    def __init__(self, message, status):
        super().__init__(message)
        self.status = status


def pantry_category_for(categories):
    value = categories.casefold()
    if any(term in value for term in ("yogurt", "yoghurt", "yaourt")):
        return "Yogurt"
    if any(term in value for term in ("fruit", "fruits", "buah")):
        return "Buah Segar"
    if any(term in value for term in ("vegetable", "vegetables", "sayur")):
        return "Sayuran"
    if any(
        term in value for term in ("dairy", "dairies", "milk", "cheese", "susu")
    ):
        return "Susu"
    if any(
        term in value
        for term in (
            "meat",
            "fish",
            "seafood",
            "poultry",
            "egg",
            "eggs",
            "protein",
            "tofu",
            "tempe",
        )
    ):
        return "Protein"
    if any(
        term in value
        for term in (
            "bread",
            "cereal",
            "grain",
            "rice",
            "pasta",
            "flour",
            "legume",
            "bean",
            "beans",
        )
    ):
        return "Bahan Pokok"
    return ""


def search_products(query, category=""):
    query = query.strip()[:80]
    category = category.strip()[:60]
    if len(query) < 2:
        raise ProductSearchError("Masukkan minimal dua karakter.", 400)

    key = "off:v3:" + hashlib.sha256((query + "|" + category).encode()).hexdigest()
    products = cache.get(key)
    if products is not None:
        return products
    if not cache.add("off-search-gate", True, SEARCH_INTERVAL_SECONDS):
        raise ProductSearchError(
            "Pencarian Open Food Facts baru saja digunakan. Tunggu beberapa detik sebelum mencoba lagi.",
            429,
        )

    # Quote user text because the search service interprets Lucene operators.
    expression = json.dumps(query, ensure_ascii=False)
    if category:
        tag = category.lower().replace(" ", "-")
        if tag in ("dairy", "en:dairy"):
            tag = "en:dairies"
        elif ":" not in tag:
            tag = "en:" + tag
        expression += " AND categories:" + json.dumps(tag, ensure_ascii=False)
    params = {
        "q": expression,
        "page_size": 8,
        "fields": "code,product_name,categories,image_front_small_url",
    }
    try:
        response = requests.get(
            SEARCH_URL,
            params=params,
            headers={"User-Agent": settings.OFF_USER_AGENT},
            timeout=SEARCH_TIMEOUT,
        )
        if response.status_code == 429:
            retry_after = str(response.headers.get("Retry-After", "")).strip()
            wait = (
                f" sekitar {retry_after} detik"
                if retry_after.isdigit()
                else " beberapa saat"
            )
            raise ProductSearchError(
                "Open Food Facts sedang membatasi pencarian. "
                f"Coba lagi{wait} atau isi nama produk secara manual.",
                429,
            )
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict) or not isinstance(
            payload.get("hits"), list
        ):
            raise ValueError("Unexpected product payload")
        products = []
        for product in payload["hits"]:
            if not isinstance(product, dict) or not product.get("product_name"):
                continue
            tags = product.get("categories") or []
            categories = ", ".join(str(tag) for tag in tags)[:160] if isinstance(tags, list) else str(tags)[:160]
            products.append(
                {
                    "name": str(product.get("product_name", ""))[:120],
                    "barcode": str(product.get("code", ""))[:32],
                    "category": categories,
                    "pantry_category": pantry_category_for(categories),
                    "image": product.get("image_front_small_url", ""),
                }
            )
    except ProductSearchError:
        raise
    except requests.Timeout as error:
        raise ProductSearchError(
            "Open Food Facts terlalu lama merespons. Coba lagi beberapa saat "
            "atau isi nama produk secara manual.",
            503,
        ) from error
    except (requests.RequestException, ValueError, TypeError) as error:
        raise ProductSearchError(
            "Open Food Facts belum dapat dihubungi. Isi data secara manual atau coba lagi nanti.",
            503,
        ) from error
    cache.set(key, products, CACHE_SECONDS)
    return products
