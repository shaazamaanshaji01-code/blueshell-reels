# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd023', 'joint_family', 'B', 'homestay', 'വലിയ കുടുംബത്തിന് ഒരു ബോട്ട് മതിയോ?', [('A', 'wide', 'ജോമോനേ, ധാരാളം പേരുള്ളപ്പോൾ എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'V', 'ടീനേ, മുറികളുടെ എണ്ണവും സൗകര്യങ്ങളും എന്ത്?'), ('A', 'A', 'ബോട്ടിലെ അംഗങ്ങളുടെ പരിധി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വലിയ കുടുംബ യാത്ര\nകൃത്യമായി ചോദിച്ചറിയുക', topics.CTAS['family'][0], theme='faq',
 cap_ml='വലിയ കുടുംബവുമായി ഒരു യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? അംഗങ്ങളുടെ എണ്ണവും മുറികളും മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരങ്ങൾ ഉപകാരപ്രദമാണോ?',
 cap_en='Traveling with a large family? Ask about bedroom counts and guest limits clearly before confirming. Did you check all details in writing?',
 cap_mg='Valiya kuttumbamayi oru yathra pokumbol shradhikkanda pradhana karyangal entokke yanathu? Angagalude ennum murikalum munkooti chodikkuka. Is this helpful?')
