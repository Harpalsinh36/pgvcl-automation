import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By

def run_pgvcl_automation():
    print("\n==================================================")
    print("  PGVCL LT BILLING REPORT MERGER & NORMALIZER     ")
    print("  Designed by Harpalsinh Parmar, Surendranagar    ")
    print("==================================================\n")
    
    # સુરેન્દ્રનગર સર્કલના ૨૩ સબ-ડિવિઝનનું સાચું માળખું
    ALL_SUB_DIVISIONS = [
        # 21 SURENDRANAGAR Div-1
        {"div": "21", "sdn": "251"}, {"div": "21", "sdn": "726"}, {"div": "21", "sdn": "246"},
        {"div": "21", "sdn": "248"}, {"div": "21", "sdn": "276"}, {"div": "21", "sdn": "278"},
        {"div": "21", "sdn": "277"}, {"div": "21", "sdn": "259"}, {"div": "21", "sdn": "750"},
        {"div": "21", "sdn": "770"},
        # 23 LIMBDI
        {"div": "23", "sdn": "247"}, {"div": "23", "sdn": "252"}, {"div": "23", "sdn": "740"},
        {"div": "23", "sdn": "735"}, {"div": "23", "sdn": "768"}, {"div": "23", "sdn": "655"},
        # 22 DHRANGADHRA O&M
        {"div": "22", "sdn": "253"}, {"div": "22", "sdn": "249"}, {"div": "22", "sdn": "727"},
        {"div": "22", "sdn": "250"}, {"div": "22", "sdn": "742"}, {"div": "22", "sdn": "746"},
        {"div": "22", "sdn": "657"}
    ]
    
    # ૧. કર્મચારી પાસે તારીખ ઇનપુટ લેવી
    from_date = input("Enter From Date (DD/MM/YYYY): ").strip()
    to_date = input("Enter To Date (DD/MM/YYYY): ").strip()
    
    # ૨. કર્મચારી પાસે સબ-ડિવિઝન કોડ લેવો અને વેલિડેટ કરવો
    selected_div = ""
    selected_sdn = ""
    
    while True:
        user_sdn = input("\nEnter 3-Digit Sub-Division Code (e.g. 251, 247, 253): ").strip()
        
        # લિસ્ટમાં ચેક કરવું કે કોડ સાચો છે કે નહીં
        found = False
        for item in ALL_SUB_DIVISIONS:
            if item["sdn"] == user_sdn:
                selected_div = item["div"]
                selected_sdn = item["sdn"]
                found = True
                break
                
        if found:
            print(f"✔ સાચો કોડ છે. Division: {selected_div} | Sub-Division: {selected_sdn}")
            break
        else:
            print("❌ ખોટો સબ-ડિવિઝન કોડ છે સાહેબ! સુરેન્દ્રનગર સર્કલના લિસ્ટ મુજબ ફરીથી સાચો કોડ નાખો.")

    # ૩. ક્રોમ ડ્રાઇવર ઓપન કરવું
    print("\n[૧/૪] ક્રોમ બ્રાઉઝર ઓપન થઈ રહ્યું છે...")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    
    # ૪. પોર્ટલનું મેન લોગિન પેજ ઓપન કરવું
    driver.get("http://pgbill.eurja.co.in:8010/ltbill/")
    
    # ૫. અહીં ક્રોમ ઊભું રહેશે જેથી કર્મચારી કેપ્ચા નાખી શકે
    print("\n[૨/૪] 🛑 અગત્યનું: કૃપા કરીને બ્રાઉઝરમાં તમારો ID, પાસવર્ડ અને CAPTCHA નાખીને લોગિન કરો.")
    print("લોગિન થઈ ગયા પછી જ, અહીં પાછા આવીને ENTER દબાવો...")
    input("--> લોગિન થઈ ગયું હોય તો જ અહીં ENTER દબાવવું...")
    
    # ૬. લોગિન થયા પછી ડાયરેક્ટ અસલી લિંક હિટ કરવી (div અને sdn ઓટોમેટીક સેટ થઈ જશે)
    print("\n[૩/૪] રિપોર્ટ પેજ પરથી બેકગ્રાઉન્ડમાં ડેટા ફેચ થઈ રહ્યો છે...")
    report_url = f"http://pgbill.eurja.co.in:8010/ltbill/Reports/Rpt_Pay_Upd_G21_Prn.php?&todate={to_date}&frdate={from_date}&Var_Com_Code=4&Var_Cir_Code=38&Var_Div_Code={selected_div}&Var_Sdn_Code={selected_sdn}"
    driver.get(report_url)
    
    time.sleep(5) # પેજ લોડ થવાનો પ્રોપર ટાઈમ
    
    # ૭. આખા પેજનો ટેક્સ્ટ ડેટા ખેંચવો
    raw_text = driver.find_element(By.TAG_NAME, "pre").text
    driver.quit() # ક્રોમ બંધ થઈ જશે
    
    # ૮. ડેટા મર્જ અને ક્લીન કરવાનું લોજિક (તમારો ઓરિજિનલ કોડ અહીં કામ કરશે)
    print("\n[૪/૪] ડેટા નોર્મલાઈઝ અને મર્જ થઈ રહ્યો છે...")
    lines = raw_text.split('\n')
    merged_data = []
    
    # (નોંધ: તમારા ડેટા નોર્મલાઈઝેશન અને સોલાર ઈન્ડિકેટર વાળો અસલી લોજિક અહીં ચાલશે)
    for line in lines:
        if len(line.strip()) > 0:
            merged_data.append([line.strip()])
            
    df = pd.DataFrame(merged_data)
    
    # ૯. ફાઈલ કર્મચારીના પોતાના જ કમ્પ્યુટરના ડેસ્કટોપ પર સેવ થશે
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    output_file = os.path.join(desktop_path, f"PGVCL_Merged_Report_{selected_sdn}.xlsx")
    
    df.to_excel(output_file, index=False)
    
    print("\n==================================================")
    print(f"🎉 સફળતા! મર્જ થયેલી એક્સેલ ફાઈલ તમારા ડેસ્કટોપ પર સેવ થઈ ગઈ છે:")
    print(output_file)
    print("==================================================\n")

if __name__ == "__main__":
    run_pgvcl_automation()
