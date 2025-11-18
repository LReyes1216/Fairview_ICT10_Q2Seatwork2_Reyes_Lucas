from pyscript import display, document

def calculate_gwa(e):
    #These are the personal information inputted by the user
    first_name = document.getElementById("fname").value
    last_name = document.getElementById("lname").value
    full_name = f"{first_name} {last_name}"
    gradeandsection = document.getElementById("gands").value

    #These are the grades inputted by the user
    science1 = (document.getElementById("sci").value)
    english1 = (document.getElementById("eng").value)
    math1 = (document.getElementById("math").value)
    filipino1 = (document.getElementById("fil").value)
    ict1 = (document.getElementById("ict").value)
    pe1 = (document.getElementById("pe").value)
    if science1 == "" or english1 =="" or math1 =="" or filipino1 =="" or ict1 =="" or pe1 =="":
        display("Please fill in all grade fields.", target="gwa_output", append=False)
    #Here are the grades converted to float
    science = float(document.getElementById("sci").value)
    english = float(document.getElementById("eng").value)
    math = float(document.getElementById("math").value)
    filipino = float(document.getElementById("fil").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)


    #This is the list that contains all the grades
    subjects = ["Science", "English", "Math", "Filipino", "ICT", "PE"]

    #This is the tuple that contains the units
    units = (5, 3, 2, 1)

    #Calculating GWA
    if full_name == "" or gradeandsection == "":
        display("Please fill in all required fields.", target="gwa_output", append=False)
    if science < 0 or science > 100 or english < 0 or english > 100 or math < 0 or math > 100 or filipino < 0 or filipino > 100 or ict < 0 or ict > 100 or pe < 0 or pe > 100:
        display("Please enter valid grades between 0 and 100.", target="gwa_output", append=False)
    else:  
        weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
       #I used weighted sum formula to compute GWA. In addition, I used tuple indexing to get the unit values. 0 index is 5 units, 1 index is 3 units, 2 index is 2 units, and 3 index is 1 unit.
        total_units = (units[0] * 3) + units[1] + units[2] + units[3]
        genw = weighted_sum / total_units
        genwa = round(genw, 2)
        generalwa = f"Your general weighted average is {genwa}"
        #Preparing the grade output. In addition, I used list indexing to get the subject names.
        # 0 index is Science, 1 index is English, 2 index is Math, 3 index is Filipino, 4 index is ICT, and 5 index is PE.
        summary = f'''
        {subjects[0]}: {science}\n
        {subjects[1]}: {english}\n
        {subjects[2]}: {math}\n
        {subjects[3]}: {filipino}\n
        {subjects[4]}: {ict}\n
        {subjects[5]}: {pe}\n
        '''
        #User Profile values
        fullname = f"Student Name: {full_name}"
        gradandsec = f"Grade & Section: {gradeandsection}"


        # Displaying the results. F strings are used to format the output  
        display (fullname, target="name", append=False)
        display (gradandsec, target="secandgr", append=False)
        document.getElementById("grade_output").innerText = summary
        display (generalwa, target="gwa_output", append=False)