# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd170', 'prewedding', 'B', 'homestay', 'ഷൂട്ട് സമയത്ത് റൂട്ട് മാറാൻ പറ്റുമോ?', [('A', 'wide', 'ജോമോനേ, ഷൂട്ടിനിടയിൽ ബോട്ടിന്റെ റൂട്ട് മാറ്റാൻ പറ്റുമോ?'), ('V', 'V', 'ടീനേ, റൂട്ടുകൾ ഓരോ ബോട്ടിനും ദിവസത്തിനും മാറും.'), ('A', 'A', 'അപ്പോൾ നമ്മൾ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'റൂട്ട് സംബന്ധിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'V', 'അതും വാട്സാപ്പിൽ എഴുതി വാങ്ങി വെക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഇപ്പോൾ തന്നെ ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'റൂട്ട് വിവരങ്ങൾ\nഎഴുതി വാങ്ങുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഷൂട്ട് സമയത്ത് റൂട്ടുകൾ ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. അതിനാൽ റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Routes for shoots vary by boat and day. Always ask the operator and get the route details in writing on WhatsApp.',
 cap_mg='Shoot samayathu route maarumbol boat-inanusarichu maarum. Athinaal route details WhatsApp-il vaanguka.')

