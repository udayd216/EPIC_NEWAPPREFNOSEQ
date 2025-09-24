import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import oracledb
import time
from datetime import datetime

# Initialize Oracle client and establish connection
oracledb.init_oracle_client()
conn = oracledb.connect(user="EPIC2024", password="EPIC$8179", dsn="172.18.6.94:1522/ORCL")
cur = conn.cursor()

driver = webdriver.Firefox()
driver.maximize_window()

driver.get("https://voters.eci.gov.in/login")

v_process_user = 'UDAY_1'
if v_process_user == 'UDAY_1':
    user_ranges = {
        'UDAY_1': (1, 4000),
        'UDAY_2': (4001, 8000),
        'UDAY_3': (8001, 12000),
        'UDAY_4': (12001, 16000),
        'UDAY_5': (16001, 20000),
        'UDAY_6': (20001, 24000),
        'UDAY_7': (24001, 28000),
        'UDAY_8': (28001, 32000),
        'UDAY_9': (32001, 36000),
        'UDAY_10': (36001, 40000)
    }

start_sno, end_sno = user_ranges.get(v_process_user)
Sno = start_sno

# Fetch data from the database with a single query
str_selectAppRefno = "SELECT SNO, APPREFNO FROM \
( \
    SELECT  ROW_NUMBER() OVER(ORDER BY APPREFNO) SNO ,APPREFNO FROM INPUT_APPREFSEQ_NEW WHERE FORMTYPE = 'NEW_24A_SEQ' AND PROCESS_STATUS = 0  \
) WHERE SNO >='"+str(start_sno)+"' AND  SNO <='"+str(end_sno)+"' ORDER BY SNO"

cur.execute(str_selectAppRefno)
res = cur.fetchall()
print(res)


# Credentials for login
Mob_Epicno_input_box = driver.find_element(By.NAME, "mobOrEpic").send_keys("7780713642")
password_input_box = driver.find_element(By.NAME, "password").send_keys("Superman@123")
time.sleep(40)

login_url = "https://voters.eci.gov.in/home/track"

# Iterate over the rows fetched from the database
driver.get(login_url)  
driver.maximize_window()

for row in res:
    v_APPREFNO = row[1]
    print(v_APPREFNO)
    try:
        WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.NAME, 'refNo')))
        Username = driver.find_element(By.NAME, "refNo")
        Username.clear()
        WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.NAME, 'refNo')))
        Username.send_keys(v_APPREFNO)

        password = Select(driver.find_element(By.NAME, "state"))
        WebDriverWait(driver, 1).until(EC.presence_of_element_located((By.NAME, 'state')))
        password.select_by_value("S01")

        submit_btn = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[4]/div/button')
        WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[4]/div/button')))
        submit_btn.click()

        AppRefnoVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[2]').text
        StatenameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[3]').text
        AcVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[4]').text
        FnameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[5]').text
        LnameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[6]').text
        FormtypeVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[7]').text
        SubmissiondateVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[8]').text
        CurrentstatusVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[9]').text

        try:
            submitval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[1]/h4')
        except:
            dropdown_btn = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[10]/b/i')
            WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[10]/b/i')))
            dropdown_btn.click()

        ec_submitted_val = 0
        ec_submitted_dt = ''
        ec_bloassigned_val = 0
        ec_bloassigned_dt = ''
        ec_fieldverified_val = 0
        ec_fieldverified_dt = ''
        ec_accepted_rejected_val = 0
        ec_accepted_rejected_dt = ''
        ec_accepted_rejected_reason =''
        ec_epic = 0
        ec_epic_val = ''
        try:
            submitval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[1]/h4').text

            str_submitted = submitval.split("\n")
            ec_submitted_val = 1 #str_submitted[0]
            ec_submitted_dt = str_submitted[1].replace("T", " ")
        except Exception:
            Submitted = ''

        try:
            Bloassignedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[2]/h4').text

            str_bloassigned = Bloassignedval.split("\n")

            if (str_bloassigned[0] == "Rejected"):
                ec_accepted_rejected_val = 2   

                ec_accepted_rejected_dt = str_bloassigned[1].replace("T", " ")

                if (ec_accepted_rejected_val == 2):
                    ec_accepted_rejected_reason = str_bloassigned[2].replace("Reason: ", "").replace("'","")
                else:
                    ec_accepted_rejected_reason = ''
            else:                    
                ec_bloassigned_val = 1 #str_bloassigned[0]
                ec_bloassigned_dt = str_bloassigned[1].replace("T", " ")
        except Exception:
            Bloassignedval= ''

        try:
            Field_Verifiedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[3]/h4').text

            str_fieldverified = Field_Verifiedval.split("\n")
            ec_fieldverified_val = 1 #str_fieldverified[0]
            ec_fieldverified_dt = str_fieldverified[1].replace("T", " ")

        except Exception:
            Field_Verifiedval = ''

        try:
            Accept_rejectval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[4]/h4').text

            str_accepted_rejected = Accept_rejectval.split("\n")

            if (str_accepted_rejected[0] == "Accepted"):
                ec_accepted_rejected_val = 1
            elif (str_accepted_rejected[0] == "Rejected"):
                ec_accepted_rejected_val = 2   
            else:
                ec_accepted_rejected_val = 0   

            ec_accepted_rejected_dt = str_accepted_rejected[1].replace("T", " ")

            if (ec_accepted_rejected_val == 2):
                ec_accepted_rejected_reason = str_accepted_rejected[2].replace("Reason: ", "").replace("'","")
            else:
                ec_accepted_rejected_reason = ''    
        except Exception:
            Accept_rejectval = ''

        try:
            EPICGeneratedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[5]/h4').text

            str_epic_val = EPICGeneratedval.split("\n")
            ec_epic = 1 #str_epic_val[0]
            ec_epic_val = str_epic_val[1]

            if (ec_epic == 1):
                val_process_status = 9
            else:
                val_process_status = 1
        except Exception:
            EPICGeneratedval = ''
            val_process_status = 1

        try:
            dispatched_val = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[5]/h4').text
        except Exception:
            dispatched_val = ''

        Chk_AppRefFormExists = "SELECT COUNT(1) AS CNT_EXISTS FROM OUTPUT_APPREFSEQ WHERE O_APPREFNO = '" + v_APPREFNO + "' \
                                AND EC_FORMTYPE IS NOT NULL AND (V_EPIC_GENERATION = 0 OR V_ACCEPTED_REJECTED IN(0,1))"
        cur.execute(Chk_AppRefFormExists) # Execute an statement
        res_exists = cur.fetchall()

        for rw in res_exists:
            v_formexist = rw[0]  

            if (v_formexist == 0):
                insert_voter = \
                "INSERT INTO OUTPUT_APPREFSEQ (VOTERAPPSLNO, O_APPREFNO, I_APPREFNO, EC_STATE, EC_AC, EC_FIRSTNAME, EC_LASTNAME, EC_FORMTYPE, \
                EC_SUBMISSION_DT, EC_CURRENTSTATUS, EC_VALIDSTATUS, V_SUBMITTED, V_SUBMIITED_DT, V_BLOAPPOINTED, V_BLOAPPOINTED_DT, \
                V_FIELD_VERIFIED, V_FIELD_VERIFIED_DT, V_ACCEPTED_REJECTED, V_ACCEPTED_REJECTED_DT, V_ACCEPTED_REJECTED_REASON,\
                V_EPIC_GENERATION, V_EPIC_GENERATION_VALUE, PROCESS_USER, PROCESS_STATUS, NEWAPPREFSEQ_TYPE, V_DISPATCHED) \
                VALUES ('"+ str(Sno) +"', '"+ AppRefnoVal +"','"+ v_APPREFNO +"', '"+ StatenameVal +"', '"+ AcVal +"','"+ FnameVal +"', '"+ LnameVal +"', \
                '"+ FormtypeVal +"', TO_DATE('"+SubmissiondateVal+"','DD-MM-YYYY'), '"+ CurrentstatusVal +"', 1, '"+ str(ec_submitted_val)+"', '"+ ec_submitted_dt +"', \
                '"+ str(ec_bloassigned_val)+"', '"+ ec_bloassigned_dt +"', '"+ str(ec_fieldverified_val)+"', '"+ ec_fieldverified_dt +"', \
                '"+ str(ec_accepted_rejected_val)+"', '"+ ec_accepted_rejected_dt +"', '"+ ec_accepted_rejected_reason +"', \
                '"+ str(ec_epic)+"', '"+ ec_epic_val +"', '"+ v_process_user +"', '"+ str(val_process_status) +"', 'NEW_100124', '"+ dispatched_val +"')"

                cur.execute(insert_voter) # Execute an INSERT statement
                conn.commit() # Commit the changes to the database

                update_regStatus = "UPDATE INPUT_APPREFSEQ_NEW SET PROCESS_USER = '"+ v_process_user +"',PROCESS_STATUS = '"+ str(val_process_status) +"' WHERE APPREFNO = '"+ v_APPREFNO +"'"
                cur.execute(update_regStatus) # Execute an UPDATE statement
                conn.commit() # Commit the changes to the database
            else:
                Update_voter = \
                "UPDATE OUTPUT_APPREFSEQ SET EC_CURRENTSTATUS ='"+ CurrentstatusVal +"', V_SUBMITTED = '"+ str(ec_submitted_val)+"', V_SUBMIITED_DT = '"+ ec_submitted_dt +"', V_BLOAPPOINTED = '"+ str(ec_bloassigned_val)+"', V_BLOAPPOINTED_DT = '"+ ec_bloassigned_dt +"', \
                V_FIELD_VERIFIED = '"+ str(ec_fieldverified_val)+"', V_FIELD_VERIFIED_DT = '"+ ec_fieldverified_dt +"', V_ACCEPTED_REJECTED = '"+ str(ec_accepted_rejected_val)+"', V_ACCEPTED_REJECTED_DT = '"+ ec_accepted_rejected_dt +"', V_ACCEPTED_REJECTED_REASON = '"+ ec_accepted_rejected_reason +"',\
                V_EPIC_GENERATION = '"+ str(ec_epic)+"', V_EPIC_GENERATION_VALUE = '"+ ec_epic_val +"', PROCESS_USER = '"+ v_process_user +"', PROCESS_STATUS = '"+ str(val_process_status) +"', NEWAPPREFSEQ_TYPE = 'NEW_6_SEQ', V_DISPATCHED ='"+ dispatched_val +"' WHERE O_APPREFNO = '"+ AppRefnoVal +"'"

                cur.execute(Update_voter) # Execute an INSERT statement
                conn.commit() # Commit the changes to the database

                update_regStatus = "UPDATE INPUT_APPREFSEQ_NEW SET PROCESS_STATUS = '"+ str(val_process_status) +"', PROCESS_USER = '"+ v_process_user +"' WHERE APPREFNO = '"+ v_APPREFNO +"'"
                cur.execute(update_regStatus) # Execute an UPDATE statement
                conn.commit() # Commit the changes to the database
    except:
        update_regStatus = "UPDATE INPUT_APPREFSEQ_NEW SET PROCESS_USER = '"+ v_process_user +"',PROCESS_STATUS = '5' WHERE APPREFNO = '"+ v_APPREFNO +"'"
        cur.execute(update_regStatus) # Execute an UPDATE statement
        conn.commit() # Commit the changes to the database

driver.quit()
cur.close()
conn.close()
