# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt243', 'first_family_trip', 'A', 'homestay', '3 കാര്യം: ആദ്യ യാത്രയ്ക്ക്', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര. എന്താണ് പ്രധാനപ്പെട്ടത്?'), ('V', 'V', 'ടീനേ, ലൈഫ് ജാക്കറ്റ് സൈസ്, ബോർഡിംഗ് രീതി, ബാത്ത്റൂം എളുപ്പം എന്നിവ ചോദിക്കുക.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ ചോദിക്കണോ?'), ('V', 'wide', 'അതെ, എഴുത്ത് ലഭിക്കുക. അത് സുരക്ഷിതമാക്കും.'), ('V', 'V', 'മുൻകൂട്ടി അറിഞ്ഞെടുക്കുന്നത് യാത്രയെ സുഗമമാക്കും.'), ('A', 'wide', 'ആദ്യ യാത്രയ്ക്ക് ഇത് വളരെ സഹായിക്കും.')],
 '3 കാര്യം ചോദിക്കൂ\nവാട്സാപ്പിൽ എഴുതിയത്', topics.CTAS['family'][0], theme='tip',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ 3 കാര്യം ചോദിക്കുക: ലൈഫ് ജാക്കറ്റ് സൈസ്, ബോർഡിംഗ് രീതി, ബാത്ത്റൂം എളുപ്പം. ഇത് യാത്രയെ സുഗമമാക്കും. നിങ്ങളുടെ കുടുംബത്തിന് എന്താണ് വേണ്ടത്?',
 cap_en='For your first houseboat trip, ask 3 things: life jacket size, boarding method, bathroom ease. This makes the journey smoother. What does your family need?',
 cap_mg='Aadhyamaayi houseboat yatra cheyumppol 3 kaaryam chodikku: life jacket size, boarding riithi, bathroom eluppam. Ithu yathraye sugamamaakum. Ninge kudumbathinu enthaanu vendath?')

