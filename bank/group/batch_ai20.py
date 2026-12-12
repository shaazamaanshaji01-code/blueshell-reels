# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd097', 'big_gang', 'A', 'houseboat', 'വലിയ സംഘം വരുമ്പോൾ എത്ര പേർ കയറാം?', [('A', 'wide', 'ബൈജൂ, കൂടുതൽ ആളുകൾ ഉണ്ടെങ്കിൽ ബോട്ട് മാറേണ്ടി വരുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എത്ര പേർക്ക് ഒരു ബോട്ട് എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആദ്യം തന്നെ ആളെണ്ണം പറഞ്ഞ് ചോദിക്കൂ.')],
 'ആളെണ്ണം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘം യാത്ര പോകുമ്പോൾ ആളെണ്ണത്തിന്റെ കാര്യം ശ്രദ്ധിക്കണം. ബോട്ടിന്റെ ശേഷി ഓരോന്നിലും വ്യത്യാസപ്പെട്ടിരിക്കും. കൃത്യമായ വിവരം ചോദിച്ചറിഞ്ഞോ?',
 cap_en='When a large group travels, capacity matters. It varies by boat. Did you ask clearly?',
 cap_mg='Valiya sangam yathra pokumbol alennathinte karyam sradhikkanam. Botinte seshi oronnilum vyathyasappettirikkum. Kruthyaya vivaram choadicharinjyo?')

duo('grd102', 'college_friends', 'B', 'houseboat', 'ഗ്രൂപ്പ് യാത്രയിൽ സംഗീതം വെയ്ക്കാമോ?', [('A', 'wide', 'ബൈജൂ, കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ പാട്ട് വേണമെന്ന് തോന്നും.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ എല്ലാ ബോട്ടിലും ഇത് അനുവദിക്കുമോ?'), ('A', 'A', 'പാട്ട് വെക്കുന്നതിൽ നിബന്ധനകൾ ഉണ്ടാകാം.'), ('V', 'wide', 'നിയമങ്ങൾ എന്താണെന്ന് മുൻകൂട്ടി ചോദിക്കൂ.')],
 'പാട്ട് വെക്കുന്ന\nനിയമങ്ങൾ ചോദിച്ചറിയൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ പാട്ട് വെക്കുന്നതിനെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. ഇതിന്റെ നിയമങ്ങൾ ഓരോ ബോട്ടിനും വ്യത്യസ്തമാണ്.',
 cap_en='Friends often wonder about playing music on board. Rules differ for each boat.',
 cap_mg='Koottukar othukoodumbol pattu vekkunnathinekkurichu palarkkum samshayamundu. Ithinte niyamangal oru boatinum vyathyasamanu.')
