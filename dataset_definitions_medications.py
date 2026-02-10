#Import some commands and import some tables

from ehrql import codelist_from_csv, days, show
from ehrql.tables.core import clinical_events, medications

#Establish the index date

index_date = "2024-03-31"

#Define the code objects by using the codelist language tool and calling up the relevant codelists
proteinuria_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-prt_cod.csv", column="code")
microalbuminuria_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-mal_cod.csv", column="code")
ace_codes = codelist_from_csv("codelists/opensafely-ace-inhibitor-medications.csv", column="code")
arb_codes = codelist_from_csv("codelists/opensafely-angiotensin-ii-receptor-blockers-arbs.csv", column="code")

#Define event objects using the place where the data live (eg, clinical_events) fused to a modifier (where) using a '.' and then setting out the condition (the date is on or before the index date - I wonder why <= is not used? 
previous_events = clinical_events.where(clinical_events.date.is_on_or_before(index_date))
#Define the object recent_meds by using the data source (medications), modified by a '.' fused modifier (where) and then sets out the conditions - here it is when the date of the medication event is on or between 180days before the index date and the index date)
recent_meds = medications.where(medications.date.is_on_or_between(index_date - days(180), index_date))
#Define the proteinuria object by calling the datasource 'clinical_events'and fusing it with a modifier (where) and then stating the conditions (when the clinical event code matches one of those in the proteinuria codelist), and then seeing if these conditions are met, patient by patient, and giving a boolean T/F response. 
has_proteinuria_diagnosis = (
    previous_events
    .where(clinical_events.snomedct_code.is_in(proteinuria_codes))
    .exists_for_patient()
)

has_microalbuminuria_diagnosis = (
    previous_events
    .where(clinical_events.snomedct_code.is_in(microalbuminuria_codes))
    .exists_for_patient()
)

has_arb_treatment = (
    recent_meds
    .where(medications.dmd_code.is_in(arb_codes))
    .exists_for_patient()
)

has_ace_treatment = (
    recent_meds
    .where(medications.dmd_code.is_in(ace_codes))
    .exists_for_patient()
)
#Display a table with patient number, then true false for the two diagnoses and the medication
show(
    has_proteinuria_diagnosis,
    has_microalbuminuria_diagnosis,
    has_arb_treatment,
    has_ace_treatment,
)