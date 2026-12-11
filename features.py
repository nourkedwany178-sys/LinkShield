import math


shorteners = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "cutt.ly", "is.gd", "rb.gy", "shorturl.at",
              "ow.ly", "tiny.cc", "s.id", "rebrand.ly", "bl.ink", "t.ly", "v.gd", "lnkd.in", "qrco.de"]
free_hosting = ["workers.dev", "pages.dev", "vercel.app", "netlify.app", "github.io", "firebaseapp.com",
                "web.app", "repl.co", "replit.app", "glitch.me", "weebly.com", "weeblysite.com", "wixsite.com",
                "000webhostapp.com", "blogspot.com", "herokuapp.com", "ngrok.io", "ngrok-free.app", "r2.dev",
                "ipfs", "sites.google.com", "square.site", "webflow.io", "framer.app", "godaddysites.com",
                "myshopify.com", "azurewebsites.net", "appspot.com", "onrender.com", "translate.goog"]
cheap_tlds = ["xyz", "top", "icu", "click", "rest", "cfd", "sbs", "cyou", "buzz", "monster", "gq", "ml",
              "cf", "tk", "ga", "zip", "mov", "live", "shop", "online", "site", "fun", "work", "link",
              "support", "lol", "quest", "beauty", "hair", "bond", "cam", "vip", "win", "loan", "info"]
suspicious_words = ["login", "signin", "sign-in", "verify", "verification", "account", "update", "secure",
                    "security", "bank", "wallet", "confirm", "password", "billing", "suspend", "unlock",
                    "recover", "gift", "prize", "bonus", "free", "airdrop", "claim", "reward", "webscr",
                    "authenticate", "validation", "invoice", "payment", "refund", "support", "auth"]
brands = ["paypal", "apple", "icloud", "microsoft", "outlook", "office365", "netflix", "amazon", "whatsapp",
          "facebook", "instagram", "google", "binance", "metamask", "coinbase", "dhl", "fedex", "aramex",
          "linkedin", "telegram", "tiktok", "chase", "wellsfargo", "vodafone", "etisalat", "instapay",
          "banquemisr", "cibeg", "fawry", "steam", "roblox", "adobe", "dropbox", "docusign", "yahoo"]
file_ext = [".exe", ".apk", ".scr", ".bat", ".msi", ".dmg", ".bin", ".jar", ".vbs", ".ps1", ".sh", ".zip", ".rar", ".js"]
def extract_features(url):
    url = str(url).strip()
    url = url.split("://", 1)[-1]
    if url.lower().startswith("www."):
        url = url[4:]
    url = url.rstrip("/")

    host = url.split("/")[0].split("?")[0].split("#")[0]
    rest = url[len(host):]
    path = rest.split("?")[0]
    query = rest.split("?")[1] if "?" in rest else ""
    port = ":" in host
    host = host.split(":")[0].split("@")[-1].lower()
    parts = host.split(".")
    tld = parts[-1] if len(parts) > 1 else ""
    if len(parts) >= 3 and parts[-2] in ["co", "com", "org", "net", "gov", "edu", "ac"] and len(tld) == 2:
        domain = ".".join(parts[-3:])
    else:
        domain = ".".join(parts[-2:])
    domain_name = domain.split(".")[0]
    url_lower = url.lower()

    counts = {}
    for ch in host:
        counts[ch] = counts.get(ch, 0) + 1
    entropy = -sum((c / len(host)) * math.log2(c / len(host)) for c in counts.values()) if host else 0

    return {
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(path),
        "query_length": len(query),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "host_hyphens": host.count("-"),
        "num_underscores": url.count("_"),
        "num_slashes": url.count("/"),
        "num_digits": sum(c.isdigit() for c in url),
        "host_digits": sum(c.isdigit() for c in host),
        "digit_ratio": sum(c.isdigit() for c in url) / max(len(url), 1),
        "num_params": query.count("&") + 1 if query else 0,
        "num_equals": url.count("="),
        "num_percent": url.count("%"),
        "num_special": sum(url.count(c) for c in "~!$*+,;'()[]{}|"),
        "has_at": int("@" in url),
        "has_double_slash": int("//" in path),
        "has_ip": int(all(p.isdigit() for p in parts) and len(parts) == 4),
        "has_port": int(port),
        "num_subdomains": max(len(parts) - len(domain.split(".")), 0),
        "tld_length": len(tld),
        "host_entropy": round(entropy, 4),
        "longest_word": max([len(w) for w in url.replace("/", ".").replace("-", ".").replace("_", ".").replace("?", ".").replace("=", ".").split(".")] + [0]),
        "is_shortener": int(host in shorteners),
        "is_free_hosting": int(any(host == f or host.endswith("." + f) or f in host for f in free_hosting)),
        "is_cheap_tld": int(tld in cheap_tlds),
        "has_punycode": int("xn--" in host),
        "num_suspicious_words": sum(w in url_lower for w in suspicious_words),
        "brand_not_in_domain": int(any(b in url_lower for b in brands) and not any(b in domain_name for b in brands)),
        "has_file_ext": int(any(path.lower().endswith(e) for e in file_ext)),
    }


known_sites = ["google.com", "google.com.eg", "youtube.com", "youtu.be", "facebook.com", "fb.com", "instagram.com",
               "whatsapp.com", "wa.me", "x.com", "twitter.com", "tiktok.com", "linkedin.com", "snapchat.com",
               "telegram.org", "t.me", "reddit.com", "wikipedia.org", "amazon.com", "amazon.eg", "noon.com",
               "jumia.com.eg", "apple.com", "icloud.com", "microsoft.com", "live.com", "office.com", "outlook.com",
               "netflix.com", "spotify.com", "paypal.com", "github.com", "stackoverflow.com", "zoom.us",
               "yahoo.com", "bing.com", "openai.com", "chatgpt.com", "claude.ai", "anthropic.com", "kaggle.com",
               "vodafone.com.eg", "orange.eg", "etisalat.eg", "we.com.eg", "fawry.com", "instapay.eg",
               "banquemisr.com", "nbe.com.eg", "cibeg.com", "gov.eg", "cu.edu.eg", "talabat.com", "uber.com",
               "careem.com", "booking.com", "airbnb.com", "coursera.org", "udemy.com", "bbc.com", "cnn.com"]
user_content_hosts = ["docs.google.com", "drive.google.com", "sites.google.com", "forms.gle", "forms.office.com",
                      "storage.googleapis.com", "github.io", "translate.goog"]


brand_names = {"paypal": "PayPal", "icloud": "iCloud", "office365": "Microsoft", "outlook": "Microsoft",
               "whatsapp": "WhatsApp", "tiktok": "TikTok", "linkedin": "LinkedIn", "metamask": "MetaMask",
               "wellsfargo": "Wells Fargo", "dhl": "DHL", "fedex": "FedEx", "instapay": "InstaPay",
               "banquemisr": "Banque Misr", "cibeg": "CIB", "docusign": "DocuSign"}


def get_host(url):
    host = url.lower().split("://", 1)[-1].split("/")[0].split("?")[0].split("#")[0].split(":")[0].split("@")[-1]
    return host[4:] if host.startswith("www.") else host


def is_known_site(url):
    host = get_host(url)
    if any(host == h or host.endswith("." + h) for h in user_content_hosts):
        return False
    return any(host == k or host.endswith("." + k) for k in known_sites)


def find_reasons(url, f):
    url_lower = url.lower()
    host = get_host(url)
    tld = host.split(".")[-1]
    reasons = []

    parts = host.split(".")
    if len(parts) >= 3 and parts[-2] in ["co", "com", "org", "net", "gov", "edu", "ac"] and len(tld) == 2:
        main_name = parts[-3]
    else:
        main_name = parts[-2] if len(parts) >= 2 else host
    brand = next((b for b in brands if b in host), None)
    if brand and main_name != brand:
        reasons.append(f"Uses the name “{brand}”, but the site isn't {brand_names.get(brand, brand.capitalize())}'s")
    elif f["brand_not_in_domain"]:
        brand = next(b for b in brands if b in url_lower)
        reasons.append(f"Mentions “{brand}” in the link, but the site isn't {brand_names.get(brand, brand.capitalize())}'s")
    if any(host == h or host.endswith("." + h) for h in user_content_hosts):
        reasons.append("Made with Google Docs/Forms or a similar service, which anyone can use, including scammers")
    if f["has_ip"]:
        reasons.append("Uses a raw IP address instead of a website name")
    if f["has_punycode"]:
        reasons.append("Uses look-alike letters to copy a real website's name")
    if f["is_cheap_tld"]:
        reasons.append(f"Ends in .{tld}, a cheap domain often used for scams")
    if f["is_free_hosting"]:
        reasons.append("Hosted on a free website service that anyone can use")
    if f["is_shortener"]:
        reasons.append("Shortened link that hides where it really goes")
    if f["has_file_ext"]:
        reasons.append("Downloads a file directly, which may install something harmful")
    if f["has_at"]:
        reasons.append("Contains an “@” sign, a trick to hide the real address")
    if f["has_port"]:
        reasons.append("Uses an unusual port number")
    words = [w for w in suspicious_words if w in url_lower]
    if words:
        reasons.append("Contains words like " + " and ".join(f"“{w}”" for w in words[:2]))
    if f["host_hyphens"] >= 2:
        reasons.append("Website name has many dashes, common in fake sites")
    if f["num_subdomains"] >= 3:
        reasons.append("Has many parts before the main name, which can hide the real site")
    if f["host_entropy"] > 4 and f["host_length"] > 20:
        reasons.append("Website name looks random")
    if f["url_length"] > 100:
        reasons.append("Very long link")
    return reasons
