"""Registry tabulek — jediné místo, kde se přidává nová tabulka do appky.

Nová tabulka = jeden slovník v TABLES. Nic dalšího se neupravuje:
API, filtry, stránkování i UI se řídí tímto registrem.
"""

# align: l = vlevo, r = vpravo (čísla)
TABLES = {
    "produkt": {
        "title": "Produkty",
        "order": "code",
        "search": ["code", "title", "primary_category", "manufacturer"],
        "columns": [
            ("code", "kód", "l"), ("title", "název", "l"),
            ("availability_effective", "dostupnost", "l"),
            ("stock", "sklad", "r"), ("price_with_vat", "cena", "r"),
            ("purchase_price", "nákupka", "r"), ("primary_category", "kategorie", "l"),
            ("n_images", "fotek", "r"), ("desc_len", "popis znaků", "r"),
            ("margin_pct", "marže %", "r"),
        ],
    },
    "objednavka": {
        "title": "Objednávky",
        "order": "date DESC",
        "search": ["order_code", "status", "payment_name", "shipping_name"],
        "columns": [
            ("order_code", "objednávka", "l"), ("date", "datum", "l"), ("status", "stav", "l"),
            ("total_with_vat", "celkem", "r"), ("shipping", "doprava", "r"),
            ("payment_name", "platba", "l"), ("n_items", "položek", "r"), ("vouchers", "voucher", "l"),
        ],
    },
    "polozka": {
        "title": "Položky",
        "order": "date DESC, id DESC",
        "search": ["order_code", "product_code", "title"],
        "columns": [
            ("date", "datum", "l"), ("order_code", "objednávka", "l"), ("base_code", "kód", "l"),
            ("title", "produkt", "l"), ("quantity", "ks", "r"),
            ("price_with_vat", "cena", "r"),
        ],
    },
    "web_check": {
        "title": "Kontrola webu",
        "order": "url",
        "search": ["url", "page_availability"],
        "columns": [
            ("url", "URL", "l"), ("http_status", "HTTP", "r"), ("page_price", "cena na stránce", "r"),
            ("page_availability", "dostupnost", "l"), ("has_ldjson", "JSON-LD", "r"),
            ("title_len", "title", "r"), ("meta_desc_len", "meta popis", "r"),
        ],
    },
    "sitemap_url": {
        "title": "Sitemapa",
        "order": "kind, url",
        "search": ["url", "kind"],
        "columns": [("url", "URL", "l"), ("kind", "typ", "l"), ("lastmod", "lastmod", "l")],
    },
    "ga4_den": {
        "title": "Kanály GA4",
        "order": "date DESC, sessions DESC",
        "search": ["date", "channel", "device"],
        "columns": [
            ("date", "den", "l"), ("channel", "kanál", "l"), ("device", "zařízení", "l"),
            ("sessions", "relace", "r"), ("users", "uživatelé", "r"),
            ("transactions", "transakce", "r"), ("revenue", "obrat", "r"),
        ],
    },
    "gsc_dotaz_den": {
        "title": "GSC dotazy",
        "order": "date DESC, clicks DESC",
        "search": ["query", "date"],
        "columns": [
            ("date", "den", "l"), ("query", "dotaz", "l"), ("clicks", "prokliky", "r"),
            ("impressions", "zobrazení", "r"), ("ctr_pct", "CTR %", "r"),
            ("position", "pozice", "r"),
        ],
    },
    "gsc_stranka_den": {
        "title": "GSC stránky",
        "order": "date DESC, clicks DESC",
        "search": ["page", "date"],
        "columns": [
            ("date", "den", "l"), ("page", "stránka", "l"), ("clicks", "prokliky", "r"),
            ("impressions", "zobrazení", "r"), ("ctr_pct", "CTR %", "r"),
            ("position", "pozice", "r"),
        ],
    },
    "sklik_kampan_den": {
        "title": "Sklik kampaně",
        "order": "date DESC, cost_czk DESC",
        "search": ["campaign_name", "campaign_type", "date"],
        "columns": [
            ("date", "den", "l"), ("campaign_name", "kampaň", "l"), ("campaign_type", "typ", "l"),
            ("impressions", "zobrazení", "r"), ("clicks", "prokliky", "r"),
            ("cost_czk", "útrata Kč", "r"), ("cpc_czk", "CPC Kč", "r"),
            ("conversions", "konverze", "r"), ("pno", "PNO", "r"),
        ],
    },
    "zbozi_den": {
        "title": "Zboží.cz",
        "order": "date DESC",
        "search": ["date"],
        "columns": [
            ("date", "den", "l"), ("impressions", "zobrazení", "r"), ("clicks", "prokliky", "r"),
            ("cost_czk", "útrata Kč", "r"), ("ctr_pct", "CTR %", "r"), ("cpc_czk", "CPC Kč", "r"),
            ("conversions", "konverze", "r"), ("items_sold", "prodáno ks", "r"),
        ],
    },
    "ecomail_kampan": {
        "title": "Ecomail kampaně",
        "order": "sent_at DESC",
        "search": ["title", "subject"],
        "columns": [
            ("sent_at", "odesláno", "l"), ("title", "kampaň", "l"),
            ("recipients", "příjemců", "r"), ("delivered", "doručeno", "r"),
            ("opens", "otevřeno", "r"), ("open_rate", "otevřeno %", "r"),
            ("clicks", "prokliky", "r"), ("click_rate", "prokliky %", "r"),
            ("conversions", "konverze", "r"), ("conversion_value", "hodnota Kč", "r"),
        ],
    },
    "collabim_pozice": {
        "title": "Collabim pozice",
        "order": "date DESC, engine",
        "search": ["engine", "date"],
        "columns": [
            ("date", "týden", "l"), ("engine", "vyhledávač", "l"),
            ("avg_position", "průměrná pozice", "r"),
        ],
    },
    "collabim_rozlozeni": {
        "title": "Collabim rozložení",
        "order": "date DESC, engine",
        "search": ["engine", "date"],
        "columns": [
            ("date", "den", "l"), ("engine", "vyhledávač", "l"),
            ("top3", "top 3", "r"), ("top4_10", "4.–10.", "r"),
            ("top11_20", "11.–20.", "r"), ("top21plus", "21.+", "r"),
        ],
    },
    "merchant_produkt": {
        "title": "Merchant produkty",
        "order": "shopping_approved, offer_id",
        "search": ["offer_id", "issues", "disapproved_contexts"],
        "columns": [
            ("offer_id", "offer", "l"), ("shopping_approved", "Shopping", "r"),
            ("free_listings_approved", "Free listings", "r"),
            ("demand_gen_approved", "Demand Gen", "r"),
            ("disapproved_contexts", "zamítnuto pro", "l"), ("issues", "problémy", "l"),
        ],
    },
    "merchant_vykon": {
        "title": "Merchant výkon",
        "order": "date DESC, impressions DESC",
        "search": ["offer_id", "date"],
        "columns": [
            ("date", "den", "l"), ("offer_id", "offer", "l"), ("impressions", "zobrazení", "r"),
            ("clicks", "prokliky", "r"), ("ctr_pct", "CTR %", "r"),
        ],
    },
    "ads_kampan_den": {
        "title": "Google Ads",
        "order": "date DESC, cost_czk DESC",
        "search": ["campaign_name", "channel_type", "date"],
        "columns": [
            ("date", "den", "l"), ("campaign_name", "kampaň", "l"), ("channel_type", "typ", "l"),
            ("impressions", "zobrazení", "r"), ("clicks", "prokliky", "r"),
            ("cost_czk", "útrata Kč", "r"), ("cpc_czk", "CPC Kč", "r"),
            ("conversions", "konverze", "r"), ("conversion_value_czk", "hodnota Kč", "r"),
        ],
    },
    "heureka_den": {
        "title": "Heureka denně",
        "order": "date DESC",
        "search": ["date"],
        "columns": [
            ("date", "den", "l"), ("visits", "návštěvy", "r"),
            ("visits_bidded", "z toho přihozené", "r"), ("orders", "objednávky", "r"),
            ("cost_czk", "náklady Kč", "r"), ("revenue_czk", "obrat Kč", "r"),
        ],
    },
    "kanaly_den": {
        "title": "Kanály denně",
        "order": "date DESC, kanal, metrika",
        "search": ["kanal", "metrika", "date"],
        "columns": [
            ("date", "den", "l"), ("kanal", "kanál", "l"), ("metrika", "metrika", "l"),
            ("hodnota", "hodnota", "r"),
        ],
    },
    "kvalita": {
        "title": "Kontroly",
        "order": "status DESC, check_name",
        "search": ["check_name", "status", "note"],
        "columns": [
            ("check_name", "kontrola", "l"), ("value", "hodnota", "r"),
            ("expected", "čekáno", "r"), ("status", "stav", "l"), ("note", "co to znamená", "l"),
        ],
    },
    "doplneni": {
        "title": "Doplňování",
        "order": "CASE urgency WHEN 'vyprodáno' THEN 1 WHEN 'dojde dřív než dorazí' THEN 2 WHEN 'objednat' THEN 3 ELSE 4 END, revenue_12m DESC",
        "search": ["code", "title", "urgency"],
        "columns": [
            ("code", "kód", "l"), ("title", "název", "l"), ("urgency", "stav", "l"),
            ("stock", "sklad", "r"), ("cover_days", "pokrytí dní", "r"),
            ("velocity_day", "ks/den", "r"), ("order_qty", "objednat ks", "r"),
            ("order_value", "nákup Kč", "r"), ("revenue_12m", "obrat 12m", "r"),
        ],
    },
    "prodejni_akce": {
        "title": "Prodejní akce",
        "order": "priority, revenue_at_risk DESC, stock_value DESC",
        "search": ["code", "title", "action", "reason"],
        "columns": [
            ("priority", "priorita", "r"), ("action", "akce", "l"), ("code", "kód", "l"),
            ("title", "název", "l"), ("units_90d", "ks/90 dní", "r"),
            ("cover_days", "pokrytí dní", "r"), ("stock", "sklad", "r"),
            ("stock_value", "kapitál Kč", "r"), ("revenue_at_risk", "riziko Kč/měs", "r"),
            ("margin_pct", "marže %", "r"), ("reason", "důvod", "l"),
        ],
    },
    "produkt_skore": {
        "title": "Zdraví produktů",
        "order": "rank",
        "search": ["code", "title", "grade", "flags"],
        "columns": [
            ("rank", "pořadí", "r"), ("code", "kód", "l"), ("title", "název", "l"),
            ("grade", "stupeň", "l"), ("score", "skóre", "r"),
            ("s_availability", "dostupnost", "r"), ("s_content", "obsah", "r"),
            ("s_pricing", "ceny", "r"), ("s_performance", "výkon", "r"),
            ("revenue_12m", "obrat 12m", "r"), ("margin_pct", "marže %", "r"),
            ("flags", "problémy", "l"),
        ],
    },
    "clanek": {
        "title": "Články (Advisor)",
        "order": "published DESC",
        "search": ["title", "h1", "url"],
        "columns": [
            ("published", "publikováno", "l"), ("title", "titulek", "l"),
            ("words", "slov", "r"), ("product_links", "odkazů na produkt", "r"),
            ("category_links", "odkazů na kategorii", "r"), ("has_faq", "FAQ", "r"),
        ],
    },
}


def spec(name: str):
    return TABLES.get(name)


def column_names(name: str):
    s = spec(name)
    return [c[0] for c in s["columns"]] if s else []
