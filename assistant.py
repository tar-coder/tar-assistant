import os
import datetime
import subprocess

def clear():
    os.system('clear')

def save_note():
    note = input("\n📝 သိမ်းဆည်းလိုသော မှတ်စုကို ရေးပါ: ")
    time_now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(f"[{time_now}] {note}\n")
    print("✅ မှတ်စုကို အောင်မြင်စွာ သိမ်းဆည်းပြီးပါပြီ!")

def read_notes():
    print("\n📖 သိမ်းဆည်းထားသော မှတ်စုများ -")
    print("------------------------------------------")
    if os.path.exists("notes.txt"):
        with open("notes.txt", "r", encoding="utf-8") as f:
            content = f.read()
            print(content if content else "မှတ်စု မရှိသေးပါ။")
    else:
        print("မှတ်စုဖိုင် မရှိသေးပါ။")
    print("------------------------------------------")

def check_net():
    print("\n🌐 အင်တာနက်လိုင်းနှင့် Ping စစ်ဆေးနေသည်...")
    try:
        output = subprocess.check_output(["ping", "-c", "2", "8.8.8.8"], universal_newlines=True)
        for line in output.split("\n"):
            if "time=" in line:
                ping_ms = line.split("time=")[1].split(" ")[0]
                print(f"✅ အင်တာနက် ချိတ်ဆက်မှု ကောင်းမွန်ပါသည် (Ping: {ping_ms} ms)")
                return
    except Exception:
        print("❌ အင်တာနက် ချိတ်ဆက်မှု ပြတ်တောက်နေပါသည်။")

def calculator():
    expr = input("\n🧮 တွက်ချက်လိုသည်ကို ရိုက်ပါ (ဥပမာ- 1500*3 + 500): ")
    try:
        allowed = set("0123456789+-*/.() ")
        if all(c in allowed for c in expr):
            print(f"✅ အဖြေ: {eval(expr)}")
        else:
            print("❌ ဂဏန်းနှင့် သင်္ချာသင်္ကေတများသာ ရိုက်ထည့်ပါ။")
    except Exception:
        print("❌ တွက်ချက်မှု ပုံစံ မှားယွင်းနေပါသည်။")

while True:
    print("\n==========================================")
    print("   TAR-CODER ဘက်စုံသုံး လက်ထောက် Tool   ")
    print("==========================================")
    print("1. 📝 မှတ်စု အသစ်ရေးမည်")
    print("2. 📖 မှတ်စုများ ပြန်ဖတ်မည်")
    print("3. 🌐 အင်တာနက်လိုင်း (Ping) စစ်မည်")
    print("4. 🧮 ဂဏန်းပေါင်းစက် သုံးမည်")
    print("0. 🚪 ထွက်မည်")
    
    choice = input("\nရွေးချယ်လိုသော နံပါတ်ကို ရိုက်ပါ: ").strip()
    
    if choice == "1":
        save_note()
    elif choice == "2":
        read_notes()
    elif choice == "3":
        check_net()
    elif choice == "4":
        calculator()
    elif choice == "0":
        print("\nတာ့တာပါ သူငယ်ချင်း! နောက်မှ ပြန်တွေ့မယ်နော် 👋")
        break
    else:
        print("\n[!] 0 မှ 4 အတွင်းသာ ရွေးချယ်ပါ။")
