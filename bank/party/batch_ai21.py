# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd097', 'anniversary', 'A', 'balcony', 'ആനിവേഴ്സറി യാത്ര വിജയകരമാക്കാൻ\nആദ്യം ചോദിക്കേണ്ടത് എന്താണ്?', [('A', 'wide', 'വിവേക്, റൂട്ടും ബോട്ട് സമയവും അറിയാമോ?'), ('V', 'V', 'അമ്മൂ, സമയം ഓരോ ദിവസവും മാറുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായ സമയം ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'റൂട്ടും സമയവും\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി യാത്രയ്ക്കായി ഈ വീഡിയോ പുതിയതായി ഒരു ആഘോഷം പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Send this video to a friend who is planning a new celebration trip for their anniversary.',
 cap_mg='ആനിവേഴ്സറി യാത്രയ്ക്കായി ഈ വീഡിയോ പുതിയതായി ഒരു ആഘോഷം പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.')

