# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grt273', 'college_friends', 'B', 'homestay', 'ഗ്രൂപ്പ് യാത്രയ്ക്ക് ഇത് അയക്കൂ', [('A', 'wide', 'ജോമോനേ, കൂട്ടുകാരുമായി ഹൗസ്ബോട്ട് പോകാൻ പ്ലാൻ ചെയ്യുമ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ടീനേ, ആദ്യം തന്നെ റൂൾസ് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ആളുകളുടെ എണ്ണവും പാട്ട് വെക്കുന്നതുമെല്ലാം ചോദിക്കണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം ഉടൻ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാം.')],
 'ഈ വിവരം യാത്ര പോകുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.', topics.CTAS['group'][0], theme='tip',
 cap_ml='കൂട്ടുകാരുമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this important houseboat planning tip with your travel group friend.',
 cap_mg='Kootukarumaayi houseboat yathra plan cheyyunna aa suhruthinu ithu ayachu kodukku.')

