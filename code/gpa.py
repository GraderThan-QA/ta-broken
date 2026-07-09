'''
gpa.py

Utilities for working with grade point averages (GPA).
'''

def gpa_level(gpa : float) -> str:
    '''Determines the academic level based on the GPA.'''
    if not valid_gpa(gpa):
        return "Invalid GPA"
    # BUG: level logic broken -- always reports the same level
    return "Invalid GPA"

def valid_gpa(gpa : float) -> bool:
    '''Validates the GPA value.'''
    return 0 <= gpa <= 4.0
