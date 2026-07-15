def get_day_of_week(day, month, year):
    days_names = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    
    if month == 1:
        month = 13
        year -= 1
    elif month == 2:
        month = 14
        year -= 1
        
    K = year % 100
    J = year // 100
    
    term1 = day
    term2 = (13 * (month + 1)) // 5
    term3 = K
    term4 = K // 4
    term5 = J // 4
    term6 = 2 * J
    
    h = (term1 + term2 + term3 + term4 + term5 - term6) % 7
    
    return days_names[h]


print("[+] Pure Mathematical Calendar    (Zeller's Congruence) ")
try:
    user_day = int(input("[+] Enter Day (e.g., 16): "))
    user_month = int(input("[+] Enter Month (e.g., 5): "))
    user_year = int(input("[+] Enter Year (e.g., 1956): "))

    if user_month < 1 or user_month > 12 or user_day < 1 or user_day > 31:
        print("[-] Error : Please enter a valid date.")
    else:
        result_day = get_day_of_week(user_day, user_month, user_year)
        print(f"\n[+] The date falls on a : {result_day}")

except ValueError:
    print("[-] Please enter numbers only !")
