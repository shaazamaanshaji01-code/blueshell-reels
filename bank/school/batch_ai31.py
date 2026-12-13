# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd137', 'school_teacher', 'A', 'houseboat', 'ബോട്ട് യാത്രയിൽ ഈ അബദ്ധം പറ്റരുത്', [('A', 'wide', 'ബൈജൂ, സ്കൂൾ ട്രിപ്പിൽ ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ.'), ('V', 'V', 'ലക്ഷ്മീ, എന്താണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ രേഖയായി സൂക്ഷിക്കുക.')],
 'രേഖകൾ സൂക്ഷിക്കുക\nസംശയങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ യാത്രകളിൽ ബോർഡിങ് പോയിന്റും സമയവും വളരെ പ്രധാനമാണ്. ഇത് രേഖയായി സൂക്ഷിക്കുക. ഈ റീൽ മറ്റുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Boarding point and time are very important in school trips. Keep this in writing. Send this reel to others.',
 cap_mg='School yatrakalil boarding point-um samayavum valare pradhanamanu. Ithu rekahayayi sookshikkuka. ee reel mattullavarkku send cheyyoo.')
