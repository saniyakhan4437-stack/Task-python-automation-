import pandas as pd

# 1. Leads ka data (Task ki requirement: 20-30 entries)
leads = [
    {"Name": "Jarurat Care", "Email": "info@jarurat.org", "Website": "jaruratcare.in", "Location": "Indore"},
    {"Name": "Ujjain NGO", "Email": "contact@ujjain.in", "Website": "ujjainngo.com", "Location": "Ujjain"},
    {"Name": "Seva Foundation", "Email": "help@seva.org", "Website": "sevatrust.in", "Location": "Delhi"},
    {"Name": "Green Earth", "Email": "admin@green.org", "Website": "greenearth.org", "Location": "Mumbai"},
    {"Name": "Help Age India", "Email": "info@helpage.in", "Website": "helpageindia.org", "Location": "Bhopal"},
    {"Name": "Child Rights", "Email": "reach@cry.org", "Website": "cry.org", "Location": "Bangalore"},
    {"Name": "Goonj NGO", "Email": "mail@goonj.org", "Website": "goonj.org", "Location": "Delhi"},
    {"Name": "Smile Foundation", "Email": "info@smile.org", "Website": "smilefoundation.org", "Location": "Mumbai"},
    {"Name": "Care India", "Email": "contact@care.in", "Website": "careindia.org", "Location": "Kolkata"},
    {"Name": "Give India", "Email": "support@give.org", "Website": "giveindia.org", "Location": "Indore"},
    {"Name": "Nanhi Kali", "Email": "info@nanhikali.org", "Website": "nanhikali.org", "Location": "Pune"},
    {"Name": "Pratham", "Email": "info@pratham.org", "Website": "pratham.org", "Location": "Nagpur"},
    {"Name": "Deepalaya", "Email": "admin@deepalaya.org", "Website": "deepalaya.org", "Location": "Lucknow"},
    {"Name": "Akshaya Patra", "Email": "info@akshaya.org", "Website": "akshayapatra.org", "Location": "Ujjain"},
    {"Name": "Robin Hood Army", "Email": "join@rha.org", "Website": "robinhoodarmy.com", "Location": "Indore"},
    {"Name": "Snehalaya", "Email": "info@snehalaya.org", "Website": "snehalaya.org", "Location": "Ahmedabad"},
    {"Name": "Katha NGO", "Email": "contact@katha.org", "Website": "katha.org", "Location": "Delhi"},
    {"Name": "Magic Bus", "Email": "info@magicbus.in", "Website": "magicbus.org", "Location": "Indore"},
    {"Name": "Sightsavers", "Email": "info@sightsavers.in", "Website": "sightsaversindia.org", "Location": "Ujjain"},
    {"Name": "Eklavya", "Email": "contact@eklavya.org", "Website": "eklavya.org", "Location": "Bhopal"}
]

# 2. Data Cleaning (Duplicates hatana)
df = pd.DataFrame(leads)
df = df.drop_duplicates()

# 3. Save to Excel
df.to_excel("Leads_Assignment.xlsx", index=False)

print("work done! 'Leads_Assignment.xlsx' file created.")