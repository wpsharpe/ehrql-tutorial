from ehrql import show
from ehrql.tables.core import patients, practice_registrations, clinical_events, medications

index_date = "2024-03-31"

aged_17_or_older = patients.age_on(index_date) >=17
is_alive = patients.is_alive_on(index_date)

show(aged_17_or_older, is_alive, aged_17_or_older & is_alive)

show(index_date - patients.date_of_birth)
