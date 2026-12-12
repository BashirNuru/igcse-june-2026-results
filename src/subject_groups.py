"""Subject groupings used for colour and group summaries.

These groups are this project's own choice, not Cambridge's.
"""
LANG = "Languages & literature"
STEM = "Maths, science & computing"
HUM = "Humanities & social sciences"
BCV = "Business, creative & vocational"

GROUPS = {
    # Languages & literature
    **{s: LANG for s in [
        "Arabic", "BAHASA Indonesia", "Chinese as a Second Language",
        "English as a Second Language", "English as an Additional Language",
        "First Language Arabic", "First Language Chinese", "First Language English",
        "First Language French", "First Language German", "First Language Malay",
        "First Language Portuguese", "First Language Spanish", "First Language Thai",
        "First Language Turkish", "First Language Vietnamese", "French", "German",
        "Italian", "Latin", "Literature (English)", "Literature (Spanish)", "Malay",
        "Mandarin Chinese (Foreign Language)", "Sanskrit", "Spanish", "Swahili",
        "Urdu as a Second Language", "World Literature"]},
    # Maths, science & computing
    **{s: STEM for s in [
        "Additional Mathematics", "Biology", "Chemistry", "Combined Science",
        "Computer Science", "Co-ordinated Sciences (Double)", "Environmental Management",
        "ICT", "International Mathematics", "Marine Science", "Mathematics", "Physics"]},
    # Humanities & social sciences
    **{s: HUM for s in [
        "Economics", "Geography", "Global Perspectives", "History", "Islamiyat",
        "Pakistan Studies", "Sociology"]},
    # Business, creative & vocational
    **{s: BCV for s in [
        "Accounting", "Art and Design", "Business Studies", "Design & Technology",
        "Drama", "Enterprise", "Food & Nutrition", "Music", "Physical Education",
        "Travel & Tourism"]},
}
GROUP_ORDER = [STEM, LANG, HUM, BCV]

# Cambridge IGCSE (9-1) subject names -> equivalent A*-G subject name.
# Cambridge states the 9-1 syllabuses and exams are identical to their A*-G equivalents.
NINE_ONE_EQUIVALENT = {
    "Accounting": "Accounting", "Arabic": "Arabic", "Art and Design": "Art and Design",
    "Biology": "Biology", "Business Studies": "Business Studies", "Chemistry": "Chemistry",
    "Computer Science": "Computer Science", "Co-ordinated Science": "Co-ordinated Sciences (Double)",
    "Design & Technology": "Design & Technology", "Drama": "Drama", "Economics": "Economics",
    "English as a First Language": "First Language English",
    "English as a Second Language": "English as a Second Language",
    "English as an Additional Language": "English as an Additional Language",
    "English Literature": "Literature (English)", "First Language Arabic": "First Language Arabic",
    "French": "French", "Geography": "Geography", "German": "German", "History": "History",
    "ICT": "ICT", "Italian": "Italian", "Mathematics": "Mathematics", "Music": "Music",
    "Physical Education": "Physical Education", "Physics": "Physics", "Spanish": "Spanish",
}
