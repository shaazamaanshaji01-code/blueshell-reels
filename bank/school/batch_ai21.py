# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd085', 'school_teacher', 'A', 'classroom', 'സ്കൂൾ ട്രിപ്പിൽ ഭക്ഷണം എപ്പോൾ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ട്രിപ്പിൽ ഭക്ഷണം എപ്പോൾ തരും എന്ന് സംശയമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, മെനു ഓരോ ബോട്ടിനും മാറും എന്ന് അറിയാമോ?'), ('A', 'A', 'ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ മെനു വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'ഫുഡ് ഡീറ്റെയിൽസ്\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ട്രിപ്പിലെ ഭക്ഷണ കാര്യങ്ങൾ ബോട്ട് മാറുന്നതിന് അനുസരിച്ച് മാറും. അത് എപ്പോൾ വേണമെങ്കിലും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കാം. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Food details vary by boat for school trips. Always ask and confirm via WhatsApp in advance. Share this helpful tip with your teacher friend.',
 cap_mg='School trip food details boat marum anusarichu marum. WhatsAppil chodichu urappikkuka. Share cheyyoo ithu marakkalle.')

duo('scd087', 'pta_planner', 'A', 'office', 'പിടിഎ ട്രിപ്പിൽ റൂം എത്ര?', [('A', 'wide', 'രാഹുലേ, ബോട്ടിലെ ബെഡ്റൂം കൗണ്ട് എത്രയെന്ന് അറിയാമോ?'), ('V', 'V', 'നേഹേ, ഓരോ ബോട്ടിനും ബെഡ്റൂം കൗണ്ട് വ്യത്യാസമാണ്.'), ('A', 'A', 'അതുകൊണ്ട് എണ്ണവും റൂം വിവരങ്ങളും ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പുവരുത്തുക.')],
 'ബെഡ്റൂം വിവരം\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ബെഡ്റൂമുകളുടെ എണ്ണം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Bedroom counts vary across different boats. Always check and get it in writing via WhatsApp. Send this to the PTA group admin.',
 cap_mg='PTA tripil bedroom count nokia orappikkuka. WhatsAppil details vanguka. Share cheyyu.')

duo('scd088', 'ncc_nss', 'B', 'balcony', 'എൻസിസി ട്രിപ്പിൽ റൂട്ട് ഏത്?', [('A', 'wide', 'വിവേക്, യാത്ര പോകുന്ന റൂട്ട് ഏതെന്ന് അറിയാമോ?'), ('V', 'V', 'അമ്മൂ, റൂട്ടും ക്രൂയിസിങ് സമയവും ഓരോ ദിവസവും മാറും.'), ('A', 'A', 'അതുകൊണ്ട് റൂട്ട് ഡീറ്റെയിൽസ് ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി കൺഫോം ചെയ്യുക.')],
 'റൂട്ട് വിവരം\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['school'][0], theme='new',
 cap_ml='എൻസിസി ട്രിപ്പിൽ റൂട്ടും ക്രൂയിസിങ് സമയവും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം ട്രിപ്പ് ലീഡിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Cruising routes and hours change by day and boat. Always get them confirmed via WhatsApp. Send this to your trip lead.',
 cap_mg='NCC tripil routeum cruising hoursum maram. WhatsAppil details vanguka. Send cheyyu trip leadinu.')
