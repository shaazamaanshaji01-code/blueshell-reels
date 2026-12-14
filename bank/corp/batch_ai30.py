# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd132', 'award_trip', 'A', 'sunset', 'അവാർഡ് ട്രിപ്പിൽ ആഹാര ആവശ്യങ്ങൾ പറയണോ?', [('A', 'wide', 'ലിജോ, യാത്രയ്ക്ക് മുൻപ് ആഹാര ആവശ്യങ്ങൾ വ്യക്തമാക്കുക.'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('A', 'A', 'വ്യക്തമായ വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ആശയക്കുഴപ്പമില്ലാതെ യാത്ര ആസ്വദിക്കാൻ ഇത് സഹായിക്കും.')],
 'ആഹാര ആവശ്യങ്ങൾ\nമുൻകൂട്ടി പറയുക.', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് ട്രിപ്പിൽ ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി വ്യക്തമാക്കാൻ ശ്രദ്ധിക്കുക. മെനുകൾ ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure to state food needs in advance for award trips. Menus vary by boat. Send this to a friend who needs to know this information.',
 cap_mg='Award tripil aahara aavashyangalum munkooti vyakthamakkan shraddhikkuka. Menukal oru bottile anusrichu maarum. Ee vivaram ariyenda suhruthinu ithu ayachu kodukkoo.')
