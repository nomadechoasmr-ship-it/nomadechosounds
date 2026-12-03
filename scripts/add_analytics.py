"""Insert the Google Tag Manager snippet into every HTML page of the built site.

Runs on every deploy (see .github/workflows/deploy.yml) against the _site folder,
so new articles get analytics automatically — nothing to paste by hand.

GTM is loaded after the page has finished loading, so it never slows the first paint.

Consent Mode v2: analytics cookies are denied by default for visitors in the
EEA, UK and Switzerland (the site has no consent banner), granted elsewhere.
"""
import pathlib
import sys

GTM_ID = "GTM-M7P4ZR7T"
EEA = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
       "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES",
       "SE", "IS", "LI", "NO", "GB", "CH"]

HEAD = f"""<!-- Google Tag Manager -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:{EEA!r}}});
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});
window.addEventListener('load',function(){{setTimeout(function(){{(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');}},0);}});
</script>
<!-- End Google Tag Manager -->"""

BODY = (f'<!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" '
        'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>')


def main(root: str) -> None:
    done = 0
    for page in pathlib.Path(root).rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        if GTM_ID in html or "<head>" not in html:
            continue
        html = html.replace("<head>", "<head>\n" + HEAD, 1)
        i = html.find("<body")
        if i != -1:
            j = html.find(">", i) + 1
            html = html[:j] + "\n" + BODY + html[j:]
        page.write_text(html, encoding="utf-8")
        done += 1
    print(f"GTM added to {done} pages")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site")
