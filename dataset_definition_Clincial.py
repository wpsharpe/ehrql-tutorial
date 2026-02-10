#setup  - usually just 'show' but here also importing the language tool 'codelist_from_csv'. The second line is importing the tables. 
from ehrql import codelist_from_csv, show
from ehrql.tables.core import patients, practice_registrations, clinical_events, medications

#defining the index date
index_date = "2024-03-31"

#defining the object 'diabetes_codes', using the language tool and then calling the particular codelist we want. Same for resolved codes - defining the object 'resolved codes' using  the language command 'codelist from csv' and then calling the relevant codelist.
diabetes_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-dm_cod.csv", column="code")

resolved_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-dmres_cod.csv", column="code")

#identifying the date at which the most recent diabetes diagnosis before the index date. Line by line it # defines the object 'last_diagnosis_date'
#isolates clinical events that use one of the diabetes codes
#sorts these events from earliest to latest
#isolates these events to those that are before or on the index date
#finds the last event for patient (that is the most recent within the confines of above)
#then asks for the date

last_diagnosis_date = (
    clinical_events.where(clinical_events.snomedct_code.is_in(diabetes_codes))
    .sort_by(clinical_events.date)
    .where(clinical_events.date <= index_date)
    .last_for_patient()
    .date
)
#Finds the most recent resolved date before the index date, using the same logic as the previous command - that is, isolates all the clinical events from the resolved codelist. Then sorts furthest to nearest dates. Then isolates only those that are before the index date. Then finds the final event and then asks for the date. 
last_resolved_date = (
    clinical_events.where(clinical_events.snomedct_code.is_in(resolved_codes))
    .sort_by(clinical_events.date)
    .where(clinical_events.date <= index_date)
    .last_for_patient()
    .date
)#show the results in two columns
#show(last_diagnosis_date, last_resolved_date)

#define the object 'has unresolved diabetes'. Then specifies that there is actually a diagnosis (is not null). Then takes in records where either there is no last resolved date at all or the most recent resolved date is before the most recent diagnosed date). This will isolate those with an 'active' diabetes diagnosis. 
has_unresolved_diabetes = last_diagnosis_date.is_not_null() & (
last_resolved_date.is_null() | (last_resolved_date < last_diagnosis_date)
)
# print the last diagnosis date, the last resolved date, and then the boolean output of wether there is 'active' diabetes diagnosis. Not sure if this is a patient frame or event frame. 
show(last_diagnosis_date, last_resolved_date, has_unresolved_diabetes)


#Display event frame where we see for each patient any clinical code that has one of the codes from the diabetes_codes object (which is the codelist)
##show(clinical_events.where(clinical_events.snomedct_code.is_in(diabetes_codes)).exists_for_patient())