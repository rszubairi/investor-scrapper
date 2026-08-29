import requests
import json
import csv
import time
import sys

COOKIE = """_ga=GA1.1.1092314604.1785508123; _ga_52PB286M03=GS2.1.s1786016473$o1$g0$t1786016477$j56$l0$h0; _ga_VV1Y6BQV07=GS2.1.s1786021913$o6$g1$t1786022339$j56$l0$h0; __session=eyJlbmMiOiJBMjU2R0NNIiwiYWxnIjoiZGlyIn0..7eAU_r4qg0skkwjo.Pd8TDji3KNnB_yzhQHHLT4C8ul4Y1rhV67WRiM86tSrv78J0swx2u7ErPyb2-POGXhM4pg7PFZa4tDAAd2OkvBYkJarkl24HJ0yodn-tP2ZvTcFqKVrBo1YXrW6hOb3tG-mBAM3QGasSXsgxZn_-GPZMuwlpaVNub45IngiOvQn6MVPjuQHmv8LAnYqYm2sfoaIBIusqWQ3M67dnPQAlU5AhOllEcW2FLNzNIGQUAYgqXMYFvF6_j0xYL22vNQdyFa15Mhh_levvubcUtrT8OwKqGqBoMCfFonRJl0Q9UVoHrB2NpFnpiAYbh-_NehHDRnDxTxfkX2c5_L_TP78myKzH3Wx8twAool3vSDcF-0oe5A2y4bziKkxK5uvL4NEa08tG29viOgCcbxBA3jU1BziUANiGfuk4B6Jab7EgwywtSVPkHs_OQFPyDsYA_MDfFWuo15_WZxVsc_IrYZAbviMwcIM3t4yVfnNEXIJsKfYBhNOx_BPT4gN96AYekmuXTGbXufuBy3k05cBkvD2jZIKAHioPzAouteTLQ_8a6WVUQLJEUJTeX15oFrgMh_AJCaC_u23U9DYkJ89pDb_WoGInUw9B7ydisMI4ay96JKuiflYnHP7paZZi8gb_zfDxbAihwIQ__L5P6_d6dsXmcpFIPcAkH0XLhtsT5CZp5LE7RzUEfCj6FCTyLZo5uso8VzLT7Rf0K-4Vt2UQNcnvUdwwBej4A_VxRvjxP_d-5ijkp1fLTEuaGEH5KhzjrnMn6899vM0TAYeNQIB6MNB7hjjj4R69GaYoVY17EKDW3nJAl-BX7HsGN1wDYaeiChzK1anUymuFLNzZGKZaCRjWNVQF57UFtk6WiZ-B6QfoAFMHtBXtIPxRL8hpY6gTz2qywGZRY7BhLwSPe2Wl_BO8XFJ8zwPISu9oOReSZe-F2lc7lmupR85QrUkIz30_Ts_6T8pQjuiRPq4jCCodMbwAsOI7yyCMCNdn_AlhC9oEKH5wu7Ygf8r4aJa-Bke1Iv21SgZHISIy6mNHB7IRwFJaekdMIIHmzFlKnV8zjzJ0U43jG6t8K3IEVtDJHZM0aSh2DUdyUXBd2lAbQ_AsxjBcw4eBUQtHamXpL32oelyBJMNxQPahWjaEBh8RpLFkGSDlVJXThOEzjmTLeKwLPmHrugervipCEiNeCj0JuAS6Lao2NCfw3UOg4ikx9eiYaTlo3KRMIrQvXFDoo_038bw6fqovw2tbFjtlVR-p024QYt-Y1PKOE_Unq_R9wXx5-Z0O2lhKR8ZJv7Ws8cEUvR8kcq_sLTSon4Cg07OKckvt0zaPVZ98lfityVw4TWgjfSA5I-LLHNZwDHR7gbi11HW7klbC9UC2nmP4k3jvu-Tn4KwxK3q18ymj53uykkeEmQuavcjLtZMOYYaxhnAXlWhUsBJMC_tMiXiVyiWf_sCDtbxXWzpwuCp5AYmmcR3D2Ne2UPA89Q13s6AvnzJ-1bn0i55sGw7tHs2h6dsClaQj1H9Om1gbs6NMfSS-kUhpFx6wgof7VDnestDFrE0diRi3PahB2M_FJenxFnSLZp6NZiJYb8fRFSe7m_qD2K4IMJGWwUne_PlmybQe3UBf-hsC_1xmah44Qk9hC9hBfW4LPf1ATlUZr6ZiIHY5oZAUA-GJgnjoMiX4Apz0fbYQT0mhiTHIV4weXl7NwMlq3dIQy8-8EDgR9pGNNogsVNK2MZhLCNeB3CrqpmknhscXPV1xg9zGlZUSf0fjY25Kx9Hz2YgPl7Tj2VHD1ZYSj1l441Ru3JPwRQD0RHncv_zsztvGuIO31Kryl0S_BEbxtAxKMxD88sJHwasZxflPKTTuwlZAv17bQDhgD1LXdJk9yJTW1GdYd708lRVdveyQ-Pm9jCdxQa2_42uhl9zQzYXVM6puMXmNTeeunKkWaRMy3aAezxk65fp_tzc3HQvoDyxb2cV-oEd5TWdFa-ZeFJ9HkpyU27pdhGjd1NoCUOmvvOxJf47eHyyeE87JMpju3E6JHYA5MzaQ0KbXjTm8BxR76-L_l0vN0umr9983V4rBXUUI378DdPIrNyauEZ_dKxCsaAoCupVpWFtu_nKBt74ZUY-8V5tBSRmFj7E7TpwTl5Qx76q0unPgty4UDvZ4vtsA36eOycR4jLqCMYuOIwoEWeUrUEEQ7uIk_ED-HEBx8g92ZuLMvwfzQ0ocW4HyVP3OC6PnonJJ9PSBxyzpOCkvIXLcG0TUW2WjmBIVnw96kVZvnpIVjqfknwYMiGo73DzjQouGlTTMblcktM3qwEJyTFW20mOQDXw3W9dR_kwFUfkTgCNO49jUwOQfiMgzaM8b2o49bw08NXqufiKGBD1qvfe8MNbTU_2ApDogkBVX88Na3TAfdmlBDLewT6MKmll-lXYPW-6Pqg-XAbC2TY0FWGc8sVdRIqYtpB0VCZApO_woflCBei2SU3Q0-3LdPDqGmjCfcPWtYkldb5anO14J6LgBIP533eFSGX01MKgKHQmtpPMOa68dGraDze7J5xMAYIe7LaUZR2brfp9nyOlOI-FF2UdXujurDb4SAn6lH35F2-q2J_KuZWR_ivYqqhbxQ467E0kecQS-QsDW72izYuw2euV6MtB_mLK5BnwjUOT2HLFVl4GYfmWH3W0Nuyhx8gVSNwYaU4279ffbEsBTS09wmKLIvAuDiGtjOli63-964QrGHQwWrUSofJC0bCNY3stEzk1r8Q8vdxCwEiXx44nXlcpE-68tHDZyZaVmR2hsXIekKFOuoVnFWc0RpvQ0WlPrJdOzIvQSjjZAfUrL56jHhZ1L8t862tQ-4GG_WYc25suU7cjtx9Wmg8zuQ05dbJ_pKzriAWDiu01DY1UbjHbbY4JiWnKO6bV9jJ9yGjHxL0wiH5CQoM_xW-YxcXXA2G3Ry9Cwh_jT_JJrK5TqTaMgE99BanJxZNigV_WJB6c-_20Zm91f2oqLNOYhVG6LLZS7cMWGKZyHCAM41OKvai32qc.DiNwrju050dygP1IpCMxTw; ph_phc_qwm3QYDptR83zDTESs57GocMPf46aQvrGozbBQREeng_posthog=%7B%22%24device_id%22%3A%22019fb893-d037-714d-a5dc-e1a443e9ee87%22%2C%22distinct_id%22%3A%22raheel.zubairi%40pixelenceai.com%22%2C%22%24sesid%22%3A%5B1786023978232%2C%22019fd733-66e9-7eb5-9146-c0fdca2a65d1%22%2C1786021897960%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22%24direct%22%2C%22u%22%3A%22https%3A%2F%2Fapp.thornfield.ai%2Fregister%22%7D%2C%22%24user_state%22%3A%22identified%22%7D"""

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Cookie": COOKIE,
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json"
})

def update_session():
    res = session.get("https://app.thornfield.ai/home", allow_redirects=False)
    if "Set-Cookie" in res.headers:
        # Update __session cookie if rotated
        set_cookie = res.headers["Set-Cookie"]
        if "__session=" in set_cookie:
            new_session = set_cookie.split("__session=")[1].split(";")[0]
            # Replace in headers cookie string
            cookies_dict = dict(item.strip().split("=", 1) for item in session.headers["Cookie"].split(";") if "=" in item)
            cookies_dict["__session"] = new_session
            session.headers["Cookie"] = "; ".join([f"{k}={v}" for k, v in cookies_dict.items()])
            print("Session cookie refreshed.")

update_session()

# Test POST contacts again
url = "https://app.thornfield.ai/api/v1/contacts"
res = session.post(url, json={"filters": {"stages": ["Seed"]}})
print("Contacts status:", res.status_code)
if res.status_code == 200:
    data = res.json()
    print("Contacts total:", data.get("total"))
    if data.get("data"):
        cid = data["data"][0]["contact_id"]
        print("Fetching details for:", cid)
        d_res = session.get(f"https://app.thornfield.ai/api/v1/contacts/{cid}")
        print("Detail status:", d_res.status_code)
        if d_res.status_code == 200:
            print("Detail sample:", json.dumps(d_res.json(), indent=2)[:500])
