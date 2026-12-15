# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld155', 'train_arrival', 'A', 'railway', 'ട്രെയിൻ വൈകിയാൽ\nയാത്ര മുടങ്ങുമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ വൈകിയാൽ ഞങ്ങൾ ബുക്ക് ചെയ്ത ബോട്ട് കാത്തുനിൽക്കുമോ?'), ('V', 'V', 'ഷീബേ, ഹൗസ്ബോട്ടുകൾക്ക് കൃത്യമായ ക്രൂയിസിംഗ് സമയം ഉണ്ട്, അത് വൈകിയാൽ യാത്ര കുറയും.'), ('A', 'A', 'അപ്പോൾ നഷ്ടം നമുക്കാണല്ലേ?'), ('V', 'wide', 'അതെ, ബോട്ട് ഓപ്പറേറ്ററോട് വൈകാൻ സാധ്യതയുണ്ടെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'V', 'എത്ര സമയം വരെ അവർക്ക് കാത്തുനിൽക്കാൻ പറ്റുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വെക്കുക.'), ('A', 'wide', 'എങ്കിൽ ട്രെയിൻ സ്റ്റാറ്റസ് നോക്കി അവരെ കൃത്യമായി വിവരം അറിയിക്കാം.')],
 'വൈകുമെങ്കിൽ മുൻകൂട്ടി\nവിവരമറിയിക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ട്രെയിൻ വൈകുന്നത് നിങ്ങളുടെ ആലപ്പുഴ ബോട്ട് യാത്രയെ ബാധിക്കുമോ? ചെക്ക് ഇൻ സമയത്തെക്കുറിച്ച് ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിക്കുക. ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='Will a train delay affect your Alleppey boat trip? Discuss the check-in time with your operator in advance. Save this video.',
 cap_mg='Train delay ningalude boat yathraye baadhikyumo? Check-in time-ine kurichu operatorodu munkootti samsarikkyuka. Save this video.')

