import requests
import json
import csv
import sys
import time

COOKIE = """_ga=GA1.1.1092314604.1785508123; _ga_52PB286M03=GS2.1.s1786016473$o1$g0$t1786016477$j56$l0$h0; _ga_VV1Y6BQV07=GS2.1.s1786021913$o6$g1$t1786022339$j56$l0$h0; __session=eyJlbmMiOiJBMjU2R0NNIiwiYWxnIjoiZGlyIn0..sPQsPi9wBxnqA-de.QtX1RpmU_-U5C1sh1AS_5_88FNELFVe5JshzHRlrcA0RVobYXHVLUFh8riArpaXvfo4dCSipng9KDyk2lTtuVfTXcVI2fdG_jZrYl0OsJko_SxXVG999MzA1YZ8i7mkRCBShvLkBDkSDUeTheJaH90Tjrnc5Ow2bG0mb0WjMmPvVgDdwIvx0Vt0oy8VAxqmv2S-H2es4RyatdX4_9sUXHLVpwThvC-Ash9-RjEk36cuQ79Sv34UFA-2kVRxXhNw0bjxhpDXQIIwHTMOdjT5m48xRKPwviTwU67b541biRxSc7satUUiXGHRU64DHXqW468JlYpKs5qcSgdDZGn9HN2PGzyHK5yBOsLNFLChfPSXdAYfQXk1OkRIHGUj231X6aBoFgR5j9LiEAod7Mr3P9a2m-7VqvBLNMt3qq_m-22rqTG8TOzSMNprNXd7feUr5jCvY6Q8h9auGL9RBW3P5WEzHdw2Sia9ks2B6yTqEVFGWC7HP_sSnCohU2GeBMuaZDNy1JcymZzrHCxjnUcwnV_dgJMdjkzrCon8RnXpgHyOJP85RHQElnHkiWp9ijJxId8dgbiamna_6Djdnu5kY5UgrsnfRaMCc4YonGW7QILo7WQ_AExKXgW05cT0RUHoY5QhUt0U_H2Ucz5Ys4jIjJP_V8b7c4ZeH-fKZjmk-A6DOU9Nhf4mJQZ7YkDMSUXGlnsrQaU3T6prdNbrO70ROuTGgzViYRc9LN4zAfieaQjG8HlT_qh09wVCeZlrECZ4b_lRTjGVNKscWHwGMBn61QpYdfeJYcEfEGo2k89g45xTphjEyZwDk31fwjmzFKEQcY3VW5-O7oE6l_3YBlvkyG1H-R2pw8sRRE6Ys2aCtXIvU1-QrDNItBWy5HQIsHYy5x92p_G5R5z0pqd43cwjmMWqvOMWi9FEH22QZYl_it7BUa6xQKVAmNdP8G8uVcXmMDsH6VSYnuEV1aro6xfm7mffGAESQrr9GD_VSOP4sA9sq8GY9nMBzOs5Pn8qZxw8fkTpZgSd94eFFUqUu55ODvykRG-BsO9FN-nlElTTQCDUrsGqKXRWgMY4HvdXaEu24nVhPABcVn_4_97xPsKdD87N1Nkhnli5D9Yi1zF7h6-OskSMyHqrp45jHDdfD16lWKFyGm84gk6MGVgWODDuBn7vS1a-aJpIGNzdbLMrv3Yfmx-WSp2E_JBDSFh7EPRjxgY3ZgzwXE9ALXmplkLiEmE3jWXYjqVChnDdJGOKFoncQg6zEKUe2pcOnPEiho4wRzcLIKq_esZACnwZaHPnOF947qGLar92dh41Eq32c_heJDVbO5sS9sJcdMSEg5-pe4xnVpq7mcyd0RCJUplDTMznHW23A2LArkX-bgWCL6qaiAvinhCWHT1rFfGYHaSfxPqCP0J8L6bEm71a5oT8Yr19-_dSMXPHh-TotAAnF-sWbPk8Y6mdcYyEdZIb8UbB2wkeJ2LbG5KoP0apa2jbRsE2eBEuukMxbGnN0_1zZ5efSNSOkkIxqIpbbcHuUHygBT27HBzvxt_cZmBYrbp-FjJs-r6deO0BFtPOt1hq7w3b7gHnHEeKi11NCfuqTzWuIytZWBQSd7fRohxZxYjyq1al_t7fESPJos6ek5anDVuFT-kcRkEyuK_NwX8KkoGuE54Ht_kJhFmRljyNOPbhfmdxA0LNVToF08sjgverQX6QnUo0rakGC518IxnyiIHg19tTEtoNxxhQgXBLaot1-CgO10_Ra_kDO7tj5pKgjFYcciBmZ8trutSqSVssjNjUQYkcwpL3OBYKEQ9Kaw9H9WZ6PwacnQ7_Ux7JNxNvOPgoGWSlFoo6TNcQpSwXlqm55zXZI3e_zU9IjS1DRe3CFebLT7Bf8lJbd7QD_AEngHeKRvOnV_rzbgvvRXwPe9070dk6WsOO31pzaUqm0t8jBLzwD1MN10xw-UQzgYIqwbbyndZpahAuyrLhCq53i9YeXcIk_RUN7wx8LwXwbPsSN7gwdyLVp8tuqZs38R55744VJ8hvDbJ0Vitqx87p5qc809WmmK_tzlBVjCHP3k5Gy177ZwKpKl2RIjNdXnFe_stJsCi54-iWhtno6AchgRU6YQJyELP2SRhEq7IM6N2beJV5EVYYFi90Pgqt6F5Q3LByvHX2EJ47IPzuPr2Co_sVs6DZA2zYDoJkrFBAO98_Gr8K7zZIPZwrfW2Zxxi8DueqrUBR-WDO0EVn6tbk54bTRZ33SHW5KBOAW5y3XRKKp_jB5OrCYlQEaPeKU8dUe1eDIToO7gYrQSFRapi8-8HmROlHk9t7PVyK0e7yJjXAda0ONnXkO_9El_7_LqV1To4Gva7CYIgcvX87K4UlSsQwBVeiK5NhU4DBTWvVFd_tYxxtmco95OIu3uJzkNV1S6BpCQp4-lxC65sCb2GKQHr9xIg1ZhmQVxFoT8GnE88GNRejvRoFt5pmU1SYBV1m17IF5fY6y0cPpBrhF7C_3ub3ZuDwdKW2YJmYOymp7CRUmF6R5zReDiCjHZJwwiVQyh9W2GTr25n09xjxm5PuZlbMBHc91hJ4AGkHXjdpnMbSVYe_7pT85pTB-xQtXCh-lc_W55PI2e3xL6ExbJlJAPUYTTTDZnSgWq-FQvPh_flln-8jgsNqj_nWOAgbG587qngQ8ohohdOFcaKgHXH4uIVoFWVDfs151snZ_YWmO8LWlOhy9A1GBkFvbdulaSB5aX6gs3oWuUPviKwb41eJrtJKwPzzf4yqKf-SZNRgoBkRY5iOBu4Ces9q6Y722Y01PwSAbGAcezFw8T5SqjRcJHn8VBgGXl7I2Zilr_LQvvTC1hQiVrh03QXzkJDuZPDUuJ5A0SAkkdFt6IapDZLsmXi1wkL6H9RC-v0Jy9VUf69hNnM4nGP359dsQ4YnQ4-YfuP0yTvYladCqrsiWZnYa9nddEWUtTo--EHAX9wymn4qNiLZ9UOFz32Nh2KbrU6P3GAWqidpzN_Av7ucb8CNNjtbj0yKF.zaEOqY2tsU4mG2ClWbVr9Q; ph_phc_qwm3QYDptR83zDTpESs57GocMPf46aQvrGozbBQREeng_posthog=%7B%22%24device_id%22%3A%22019fb893-d037-714d-a5dc-e1a443e9ee87%22%2C%22distinct_id%22%3A%22raheel.zubairi%40pixelenceai.com%22%2C%22%24sesid%22%3A%5B1786023978232%2C%22019fd733-66e9-7eb5-9146-c0fdca2a65d1%22%2C1786021897960%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22%24direct%22%2C%22u%22%3A%22https%3A%2F%2Fapp.thornfield.ai%2Fregister%22%7D%2C%22%24user_state%22%3A%22identified%22%7D"""

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Cookie": COOKIE,
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://app.thornfield.ai/home"
}

def test_endpoints():
    test_urls = [
        "https://app.thornfield.ai/api/investors",
        "https://app.thornfield.ai/api/v1/investors",
        "https://app.thornfield.ai/api/home",
        "https://app.thornfield.ai/home",
        "https://app.thornfield.ai/_next/data"
    ]
    
    session = requests.Session()
    session.headers.update(headers)
    
    # Test GET on home page first
    res = session.get("https://app.thornfield.ai/home", allow_redirects=False)
    print(f"Status for /home: {res.status_code}")
    print(f"Headers: {dict(res.headers)}")
    if res.status_code == 200:
        print("HTML length:", len(res.text))
        with open("home_page.html", "w") as f:
            f.write(res.text)
    else:
        print("Redirect / body sample:", res.text[:300])

if __name__ == "__main__":
    test_endpoints()
