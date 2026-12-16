# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd206', 'kids_small', 'A', 'houseboat', 'കുട്ടികൾക്ക് ബോട്ടിലെ\nഭക്ഷണം എരിവുള്ളതാണോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് ബോട്ടിൽ\nഎരിവ് കുറഞ്ഞ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, തീർച്ചയായും, നമ്മൾ അത്\nമുൻകൂട്ടി പറയണം.'), ('A', 'A', 'മെനു കാര്യങ്ങൾ എപ്പോൾ\nപറയേണ്ടി വരും?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും മെനു\nവ്യത്യസ്തമായിരിക്കും സുഹൃത്തേ.'), ('V', 'V', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ\nഭക്ഷണത്തിന്റെ വിവരം ചോദിക്കുക.'), ('A', 'wide', 'ഞങ്ങൾ മുൻകൂട്ടി തന്നെ\nമെനു ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'കുട്ടികളുടെ ഭക്ഷണത്തിനായി\nഇത് മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എരിവ് കുറഞ്ഞ ഭക്ഷണം ലഭിക്കാൻ മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിക്കുക. ഈ വിവരം ആവശ്യക്കാരായ മാതാപിതാക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Traveling with kids on a houseboat? Ask for mild food options in advance via WhatsApp. Send this to parents who need it.',
 cap_mg='Kuttikalumayi houseboat-il pokumbol erivu kuranja ഭക്ഷണം labhikkan munkootti WhatsApp-il chodikkuka. Ee vivaram avashyakaraya mathapithakkalukku ayachu kodukkoo.')
