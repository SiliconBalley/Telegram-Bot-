# LOGGING AND AUDIT TRAILTHEORY

logs = []
audittrail = []

try:
    user = input("logging/audittrail? ")
    if user.isdigit():
        raise ValueError
    if user == "logging":
        def loging():
            logs.append(
                {
                    "type": "LOGIN",
                    "tanggal": "13/08/2026",
                    "STATUS": "SUCCES"
                })
                
            logs.append(
                {
                    "type": "LOGIN",
                    "tanggal": "13/08/2026",
                    "STATUS": "SUCCES"
                })
            
            logs.append(
                {
                    "type": "LOGIN",
                    'tanggal': "13/08/2026",
                    "STATUS": "FAILED"
                })
            print(logs)
        loging()
        
    elif user == "audittrail":
        def audittraill():
            audittrail.append(
                {
            "user": "Andrew",
            "tanggal": "10/08/2026",
            "STATUS": "SUCCES"})
                
            audittrail.append({
            "user": "Bartolemus",
            "tanggal": "13/08/2026",
            "STATUS": "SUCCES"})
            
            audittrail.append({
            "user": "Yudas",
            "tanggal": "13/08/2026",
            "STATUS": "SUCCES"})
            print(audittrail)
            
        audittraill()
    else:
        print("we dont get it")
except ValueError as error:
    print("We dont get it")

