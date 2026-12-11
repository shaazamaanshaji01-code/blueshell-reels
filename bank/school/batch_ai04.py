# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd022', 'school_teacher', 'A', 'houseboat', 'ബോർഡിങ് പോയിന്റിൽ സമയം തെറ്റിയാൽ?', [('A', 'wide', 'ബൈജൂ, സമയത്ത് എത്താൻ കഴിഞ്ഞില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ലക്ഷ്മീ, യാത്രാവേളയിലെ സമയം വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ബോർഡിങ് സമയവും സ്ഥലവും കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി വെക്കുക.')],
 'സമയം തെറ്റാതെ\nയാത്ര തുടങ്ങുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='ബോർഡിങ് പോയിന്റിലും സമയത്തിലും വരാവുന്ന മാറ്റങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം? ഈ റീൽ യാത്ര ചെയ്യാൻ പോകുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to avoid changes in boarding point and time? Send this reel to friends who are planning a trip.',
 cap_mg='Boarding pointilum samayathilum varavunna maattangal engane ozhivaakkam? Ee reel yatra cheyyan pokunna friendsinu ayachu kodukku.')

duo('scd023', 'college_rep', 'A', 'jetty', 'റൂട്ടും സമയവും എങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'അജ്മലേ, യാത്രാ റൂട്ട് എല്ലാവർക്കും ഒരേപോലെയാണോ?'), ('V', 'V', 'ഫാത്തിമാ, മണിക്കൂറുകൾ ഓരോ ദിവസവും മാറാം.'), ('A', 'A', 'റൂട്ടും യാത്രാ സമയവും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ഉറപ്പിക്കുക.')],
 'കൃത്യമായ വിവരം\nഎഴുതി വാടുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='കോളേജ് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന്, അതായത് യാത്രകൾക്ക് നേതൃത്വം നൽകുന്ന ആൾക്ക്, ഈ റീൽ ഉടൻ തന്നെ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel immediately to your friend who leads college trips.',
 cap_mg='College tripukal plan cheyyunna ningalude koottukaranu, athayathu yathrakalkku nethruthwam nalkunna alkku, ee reel udan thanne ayachu kodukku.')

