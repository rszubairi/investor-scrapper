import requests
import json
import csv
import time
import os
import argparse

COOKIE = """_ga=GA1.1.1092314604.1785508123; _ga_52PB286M03=GS2.1.s1786016473$o1$g0$t1786016477$j56$l0$h0; _ga_VV1Y6BQV07=GS2.1.s1786021913$o6$g1$t1786024007$j59$l0$h0; __session=eyJlbmMiOiJBMjU2R0NNIiwiYWxnIjoiZGlyIn0..Kvnn1sAq_bg65eaV.5wb8_oYalAGI5XCaAvt2-B3VlWQ5LEZ1kaHCrINmCrsi7D8ZJtNSVIi2apdKOe-9jD_u293oteTknK0jJrtWicfclHNjUGCk0-woJWOZsbUxilEK2jPbpCxHx10oxQLH7N0oNKBFN5YJcVAty4Yaa76HwuoJe_H6-_QWBduO5-39JNzX95jvUfzJ41WTvCopFWCD8Gl4puk-nOZXJzXkqZ1fJDxHGV0vDHKn7nHYmpnwAIqqDlphsfbpU_ll1vHSP6ueXID5l_JHEOBFQRPtDacsoLkbK00X48_WxW-FirCXX8SzxRsDbtsgz_AXc39wwe9gQkeKO9Tbmo0yuLkVm64DIeQH7p8hm3kn3y-OW0HN82hVQX2Q1-xJFOUXBfWEvRKjl4ih7iHfmFfmRO3L5kuov28KfRLJnRuQeUENqG5IdtcluaoHyz1JIGzztk3eXVnH2GVOQZLXuD58-WC8OQ1U2UXuA9nfZZ8s98tBqx9eC9jLVeQDsjIc7EK2qFhwt1TFsBJDN09sQgq_raSXYVpteLv2YCspMW2EYavMa_yrpwlBQmz6fSsD-rBIZFOiGv80Y4cB4hKj9wJyG4BhGXiAMvZ94zFBVtqo3izL42IPlb4y3hBGoPqBeb_38PWETVNbocgiCMx8YOCM_q1ChpQYnLR0eb8hjZaSxbO5rPmKAA_PNJnWV2V4V-dKpy2vXhmrH_7VlFk8oLx_-s9WaT7D6EboJzZCCbzKDY1KEhkkNzcBqbRljJpGOYPImzX48B5ub9iY6DvSl81w718P0QMblwdOK2RtVG1cWOeu5wZl6XfRImrImOSJWr-srnq7KBQoS-iBgYrqtNbwmoZpFziN3PUnzF6D8BjO5TFLDZjMcw9ty4Hul_TZ1PBbGARdokYthvaHQkwtjLjuGwxq5tapl91zlpNs-GESvw2Wcy7xvjUPNXilztKm99z2e3KI5x5mJlRCMiIf7EJFm_IxcS_xUzboId3h4bMyDMzdleeG7zIaeK6Wy6j6yveIbgNKd_qHdF8FO9cf6BCZ9Wqg61V0so4q8PAjmDdM_0bEzhFpqlkbENHgce1UXkFTIxPjkjRfiUVPBIA0d7ReNJARLZWwOUn0NpdPwENJ9UqkTYnLibZHQdbZhbBK8c5K2z6HLjaqTwo_P0GcDpdNlem7LdpDMQbk5dv7tNCOPCra3Y-Ub028kQ78fL2RdQyGl_CpaLUIzPS-IIT92wGXUB0M8X_ce5EEW00dUNpeTFgGkhrp9MYlBzUsuqK3hhJ-z2xtP4nr81Ig9qGFdR9DBghisvIG2k5N3rRNuWt5wQF1V7S7zy4H8BtVUoFcMvx3cTk3PCtyqBE4rMrGmUmlyj6kLXd2PFpnTUAlbMMG_fIXfjv7B4SumEpk_lshDtQN6bpRMzKSL4qiJ0IdrIgPhf1MZd0ev5TjH-wXRUZw5tp4Rdzg2J3C6oUsO9Ob_jf-B8r0y26HVcqBP9ltfxYCwkgZxRGHvMllXP9BPJDca0jzT_swxodE95nzqxBrGTpXv9o-A-rRIczVFBNSFqirYhtLR_VCI4-K9jrqrUzmpDLj1NlEBw0ay4i2qHxhuEZ7UKgDKeIhhQoiLyxP3iBRh8piWqw9R5jM6uVEodzRlqdgeSUyuF3clFaqPWpHZwPbpkYgL9sOSNuEEDW1OgYz94i1Pih6Dd3clSWBwyDSuZju5Azh11brNk_zcPp_xiFQdVeYucs9yUituc02JCp7Dlky7cE8lsn3ar0d3Y7NQt3WwPVAyhiJNg-wK8sqDqXfb4oQoa9qvoFsP9_w2JIQdAW3dvpHRuA2cbDRrxsjiAcu8dY7OSSOmJhrLDzcL6UXXzMIQzSUL1HGdyOsMmMDiID1WiJpYZus5EhI-Z-qegIi5gYUhvfZzwGE_QQhlHELWzw6qsI5FKek7Cz_hUR1IPEl6pJRvilmYsSwyz2QZ5I4EgSU4m9QztAz_lFz-DadzW4gW8gEygbecK3ZQe9dRES8kprVWDFVCk6JQiIjPt2To34x4NipOgo9PCelHX_MFcfwEmtQKHu6aG872SZRuW7jV3x3l72DM1EggO6qO5Fo7-tAnBvD-CdxnISZVaTaUW5a2-AqCI9zTHrV7lC0GMgrLcrqLaoHvYS6nmTiPsukHfsNz2sTwfZ40M--eBhZH080eHkNJr2EIRuRiw8AZBsojGEUseHlCr03bmti-7-yCkFpPotsrdrtFO8E4j1l0rJC24SUsOoT0ss4QlRcex9PnkB2jRINn32bOZxB-G_7nJU3-FgpChDd2jbB8Q9TVw6uTMvKamD81h8vaRPHBohIW_06Q39Uez002kTuPVmwd2byBvs64nqu91nrdazhQBi34eESqxYb-ltjKz125MJgXTzRd2w0_C_KCWKhAwgH1Kw8kXzxWAneOpCXul0jJDeFGrTbbT2Oje6vTX3Aom6DZso82Uzq0G9H8DuIzfZ3zvyINw6zzoa_AiuHUGdgjvH9cnD1rjR49sMp76dAbD4mu0e1m6sGAaqKGKjbBxm7EaDnehcduDpybjK7HvVn9f_y_znk7JGz7OnA7EhWgRAWgSBx-TOkGS0tK-kT3peQfbV1N8VmxuAfP7OOq7Rk6KndKPuLahOv0SlAI5KS3s1JYZcGGcSFMxQ5pAcgyT5DLQ3soVDGcoKsDjlv7Aegab1QTqvXUYuAXFPGvoX3Z-ODTNpg_9ng2vQtOz1tLBhe6iCrGNMo6zF2KCU5HLvAS9RWnCF7hQG0IhQ_HplMJag4iw0rc-S18wVwYEG5pmWjXVUUyxbnBnEZLiu7-Ht5EOsQIOyPi7PKnDFRtTCH4GRzr3enI3hUI2U3t8saqfvWqCLMyToVvyqSR4AZt2Zl4jioRo-wzjd6bb6mh7Pdvo4v3UMnuDgub8VOzT7uZgxdRNzYgBHMC58g3OGoE71vkqQvHs5DfPKutCKhuIItkuEEalA2gELvPIBGi_BPvm7E8dEqIIyTJPIdJtjwgn3J4DmoLpGd.q7IeMliekJipN6u_O-NP1A; ph_phc_qwm3QYDptR83zDTpESs57GocMPf46aQvrGozbBQREeng_posthog=%7B%22%24device_id%22%3A%22019fb893-d037-714d-a5dc-e1a443e9ee87%22%2C%22distinct_id%22%3A%22raheel.zubairi%40pixelenceai.com%22%2C%22%24sesid%22%3A%5B1786024312338%2C%22019fd733-66e9-7eb5-9146-c0fdca2a65d1%22%2C1786021897960%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22%24direct%22%2C%22u%22%3A%22https%3A%2F%2Fapp.thornfield.ai%2Fregister%22%7D%2C%22%24user_state%22%3A%22identified%22%7D"""

headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36",
    "Cookie": COOKIE,
    "Accept": "*/*",
    "Accept-Language": "en-GB,en;q=0.9,en-US;q=0.8",
    "Content-Type": "application/json",
    "Referer": "https://app.thornfield.ai/home"
}

session = requests.Session()
session.headers.update(headers)

FIELDNAMES = [
    "contact_id", "name", "role", "seniority", "allocator", "allocatorType",
    "location", "contactCountry", "email", "emailMasked", "phone", "phoneMasked",
    "linkedin", "linkedinUrl", "twitterUrl", "facebookUrl", "hasEmail", "hasPhone",
    "hasLinkedin", "hasTwitter", "hasFacebook", "isRevealed", "investorTypes",
    "stages", "sectors", "qualityScore", "qualityRating", "qualityReason",
    "recommendation", "headshotUrl"
]

def fetch_page(page, page_size=25):
    url = "https://app.thornfield.ai/api/v1/contacts"
    payload = {
        "page": page,
        "pageSize": page_size,
        "filters": {
            "stages": ["Seed"]
        }
    }
    for attempt in range(3):
        try:
            res = session.post(url, json=payload, timeout=15)
            if res.status_code == 200:
                return res.json()
            elif res.status_code == 429:
                print(f"Rate limited on page {page}. Retrying in 5 seconds... (Attempt {attempt+1}/3)")
                time.sleep(5)
            else:
                print(f"Page {page} returned status {res.status_code}: {res.text[:100]}")
                return None
        except Exception as e:
            print(f"Error fetching page {page}: {e}")
            time.sleep(2)
    return None

def fetch_contact_detail(contact_id):
    url = f"https://app.thornfield.ai/api/v1/contacts/{contact_id}"
    for attempt in range(3):
        try:
            res = session.get(url, timeout=15)
            if res.status_code == 200:
                return res.json().get("contact", {})
            elif res.status_code == 429:
                time.sleep(3)
        except Exception as e:
            pass
    return {}

def scrape_investors(start_page=1, max_pages=10, output_file="investors.csv"):
    print(f"Extracting investors (Pages {start_page} to {start_page + max_pages - 1})...")
    
    file_exists = os.path.exists(output_file)
    mode = "a" if file_exists else "w"

    with open(output_file, mode=mode, newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()

        total_extracted = 0

        for page in range(start_page, start_page + max_pages):
            print(f"\n--- Fetching Page {page} ---")
            page_data = fetch_page(page, page_size=25)
            if not page_data or not page_data.get("data"):
                print("No data received or reached limit.")
                break

            items = page_data.get("data", [])
            total_available = page_data.get("total", 0)
            print(f"Page {page}: Got {len(items)} items (Total in DB: {total_available})")

            for item in items:
                cid = item.get("contact_id")
                detail = fetch_contact_detail(cid) if cid else {}
                
                merged = {**item, **detail}

                for key in ["investorTypes", "stages", "sectors", "qualityRating", "recommendation"]:
                    if isinstance(merged.get(key), list):
                        merged[key] = ", ".join([str(x) for x in merged[key]])

                row = {field: merged.get(field, "") for field in FIELDNAMES}
                writer.writerow(row)
                total_extracted += 1

                print(f"  [+] Scraped: {row['name']} - {row['role']} @ {row['allocator']}")
                time.sleep(0.5) # respectful delay to prevent 429

            csvfile.flush()

    print(f"\nExtracted {total_extracted} records into '{output_file}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1, help="Start page")
    parser.add_argument("--pages", type=int, default=10, help="Number of pages")
    parser.add_argument("--out", type=str, default="investors.csv", help="Output CSV path")
    args = parser.parse_args()
    
    scrape_investors(start_page=args.start, max_pages=args.pages, output_file=args.out)
