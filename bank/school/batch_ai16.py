# school: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd067', 'tuition_centre', 'B', 'ferry', 'കുട്ടികൾ ദൂരെ പോകരുത് അത്യാവശ്യമാണ്', [('A', 'wide', 'ടോണീ, ട്രിപ്പിനിടെ കുട്ടികൾ ബോട്ടിന്റെ നീളത്തിൽ ചാടി നടക്കരുത്.'), ('V', 'V', 'മീരേ, എന്തുകൊണ്ട്? മോഷ്ടിക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഉപരിബോർഡിൽ വീഴാൻ സാധ്യതയുണ്ട്, അത് അപകടകരമാണ്.'), ('V', 'wide', 'എല്ലാവരുമും ലൈഫ് ജാക്കറ്റ് ധരിച്ചിരിക്കണം, ലൈറ്റ് സെട്ടിംഗ് ഓഫ് ചെയ്യരുത്.')],
 'ലൈഫ് ജാക്കറ്റ് ധരിച്ചൂ\nസുരക്ഷ ഏറ്റവും പ്രധാനം', topics.CTAS['school'][0], theme='crm',
 cap_ml='ട്രിപ്പിനിടെ കുട്ടികളുടെ സുരക്ഷയ്ക്ക് ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് അത്യാവശ്യമാണ്. ബോട്ടിന്റെ നീളത്തിൽ ചാടി നടക്കുന്നത് അപകടകരമാണ്. നിങ്ങളുടെ കുട്ടികൾക്കും ഇത് ചെയ്യിക്കുന്നുണ്ടോ?',
 cap_en='During the trip, wearing life jackets is crucial for student safety. Running across the boat is dangerous. Are you ensuring your students do this?',
 cap_mg='Trip-nithe kudikalude surakshayku life jacket dharikkavattum athavashyam. Boat-nithe neelathil chaudi nadakkavattum apkadaram. Nee kudikalukkum idu cheyyi kkundo?')

duo('sct070', 'college_rep', 'A', 'veranda', '3 കാര്യം: കോളേജ് ട്രിപ്പ് സുരക്ഷ', [('A', 'wide', 'ബാലാ, ഒരാൾ കോർഡിനേറ്റർ, എണ്ണം കൃത്യം, ലൈഫ് ജാക്കറ്റ് ധരിക്കുക.'), ('V', 'V', 'ശാന്തേ, എന്തുകൊണ്ട് ഇത് അത്യാവശ്യമാണ്?'), ('A', 'A', 'സുരക്ഷയ്ക്ക് ഇത് അത്യാവശ്യമാണ്, ബോട്ട് ക്രൂവിനും എളുപ്പമാകും.'), ('V', 'wide', 'ലിഖിത രീതിയിൽ വ്യവസ്ഥകൾ കൈക്കൊള്ളുക.')],
 '3 കാര്യം ശ്രദ്ധിക്കൂ\nസുരക്ഷ ഏറ്റവും പ്രധാനം', topics.CTAS['school'][0], theme='tip',
 cap_ml='കോളേജ് ട്രിപ്പിന് 3 കാര്യം ശ്രദ്ധിക്കുക: ഒരാൾ കോർഡിനേറ്റർ, എണ്ണം കൃത്യം, ലൈഫ് ജാക്കറ്റ് ധരിക്കുക. ഇത് സുരക്ഷ ഉറപ്പിക്കും. നിങ്ങളുടെ ട്രിപ്പിലും ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='For college trips, keep 3 things in mind: one coordinator, exact head count, and life jackets. This ensures safety. Is your trip following this?',
 cap_mg='College trip-ku 3 karyam shradhikkuka: oarum coordinator, ennuma krytham, life jacket dharikkuka. Ithu suraksha urappikkum. Nee trip-ilum idu cheyyundo?')

