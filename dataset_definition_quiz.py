#Import functions and then import tables
from ehrql import codelist_from_csv, show, months
from ehrql.tables.core import clinical_events

#Import codelists
diabetes_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-dm_cod.csv", column="code"
)
referral_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-dsep_cod.csv", column="code"
)
mild_frailty_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-mildfrail_cod.csv", column="code"
)
moderate_frailty_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-modfrail_cod.csv", column="code"
)
severe_frailty_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-sevfrail_cod.csv", column="code"
)
hba1c_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-ifcchbam_cod.csv", column="code"
)

# Filter clinical_events to find just  records indicating a diabetes
# diagnosis. 

dm_diagnosis = clinical_events.where(clinical_events.snomedct_code.is_in(diabetes_codes))



# Create a patient series containing the date of each patient's earliest diabetes diagnosis.

    
earliest_dm_diagnosis = (dm_diagnosis
.sort_by(clinical_events.date)
.first_for_patient()
.date)
    

# Create a patient series containing the date of each patient's earliest structured education
# programme referral. (Use the referral_code codelist.)
earliest_ed = (clinical_events.where(clinical_events.snomedct_code.is_in(referral_codes))
.sort_by(clinical_events.date)
.first_for_patient()
.date)
    


# Question 3
# Create a boolean patient series indicating whether the date of each patient's earliest diabetes
# diagnosis was between 1st April 2023 and 31st March 2024. If the patient does not have a
# diagnosis, the value for in this series should be False.


                   
dm_earliest_diagnosis_date = (
    clinical_events
        .where(clinical_events.snomedct_code.is_in(diabetes_codes))
        .sort_by(clinical_events.date)
        .first_for_patient()
        .date
)
dm_first_dx_in_window = (
    dm_earliest_diagnosis_date.is_not_null()
    & (dm_earliest_diagnosis_date >= "2023-04-01")
    & (dm_earliest_diagnosis_date <= "2024-03-31")
)

# Create a patient series indicating the number of months between a patient's earliest diagnosis
# and their earliest referral.
time_dx_to_referral_window = (earliest_ed - dm_earliest_diagnosis_date).months


# Create a boolean patient series identifying patients who have been diagnosed with diabetes for
# the first time in the year between 1st April 2023 and 31st March 2024, and who have a record of
# being referred to a structured education programme within nine months after their diagnosis.

referral_within9M_daterange = (
    dm_first_dx_in_window
    & time_dx_to_referral_window.is_not_null()
    & (time_dx_to_referral_window <=9)
)



# Question 6
# Create a patient series with the date of the latest record of mild frailty for each patient.

mild_frailty_dx = clinical_events.where(clinical_events.snomedct_code.is_in(mild_frailty_codes))
mild_frailty_latest = (mild_frailty_dx
    .sort_by(clinical_events.date)
    .last_for_patient()
    .date
)



# Question 7
# Create a patient series with the date of the latest record of moderate or severe frailty for
# each patient.

mild_or_moderate_frailty = clinical_events.where(clinical_events.snomedct_code.is_in (mild_frailty_codes + moderate_frailty_codes))

mild_or_moderate_frailty_mostrecentdate = (
    mild_or_moderate_frailty
    .sort_by(clinical_events.date)
    .last_for_patient
)
dm_earliest_diagnosis_date = (
    clinical_events
        .where(clinical_events.snomedct_code.is_in(diabetes_codes))
        .sort_by(clinical_events.date)
        .first_for_patient()
        .date
)

# Question 8
# A patient may have mild, moderate and severe frailty codes in their record. A patient's frailty
# is considered to be their most recent frailty code. So if their most recent frailty code was for
# mild frailty, then we would say they have mild frailty.
# Create a boolean patient series indicating whether a patient has moderate or severe frailty, i.e
# where the patient's last record of severity is moderate or severe. If the patient does not have
# a record of frailty, the value in this series should be False.

any_frailty = clinical_events.where(clinical_events.snomedct_code.is_in (mild_frailty_codes + moderate_frailty_codes + severe_frailty_codes))

most_recent_frailty = (
    any_frailty
    .sort_by(clinical_events.date)
    .last_for_patient
    
)
has_mod_or_severe_frailty = (
    most_recent_frailty
        .snomedct_code
        .is_in(moderate_frailty_codes + severe_frailty_codes)
)
        
show(has_mod_or_severe_frailty)


# Question 9
# Create a patient series containing the latest HbA1c measurement for each patient.

# questions[9].hint()

# Question 10
# Create a boolean patient series identifying patients without moderate or severe frailty in whom
# the last IFCC-HbA1c is 58 mmol/mol or less

# questions[10].hint()


