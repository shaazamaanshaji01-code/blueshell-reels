# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd145', 'big_gang', 'B', 'houseboat', 'വലിയ സംഘം വരുമ്പോൾ എത്ര ബോട്ട് വേണം?', [('A', 'wide', 'ബൈജൂ, പലർക്കും ആളുകൾ കൂടുമ്പോൾ സംശയം വരാറുണ്ട്'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണം അനുസരിച്ച് ഇത് മാറും.'), ('V', 'wide', 'ആദ്യം തന്നെ എത്ര പേർ എന്ന് ചോദിച്ചുറപ്പിക്കൂ.')],
 'വലിയ സംഘത്തിന്\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘങ്ങൾ യാത്ര പോകുമ്പോൾ ബോട്ടിന്റെ എണ്ണം കൃത്യമായി ചോദിക്കണം. ഓരോ ബോട്ടിനും കയറാവുന്ന ആളുകളുടെ പരിധി വ്യത്യാസപ്പെടും. വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുന്നത് എപ്പോഴും നല്ലതാണ്. വലിയ സംഘത്തോടൊപ്പം യാത്ര പോകുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When big groups travel, ask clearly about boat limits and counts. Limits vary by boat. Always confirm in writing on WhatsApp. Send this to the friend who travels in a big group.',
 cap_mg='Valiya sangangal yatra pokumbol boatinte ennam chodikkanam. Limits vary by boat. WhatsApp il chodikku. Send this to the friend who travels in a big group.')

duo('grd146', 'college_friends', 'A', 'railway', 'കോളജ് കൂട്ടുകാർക്ക് റൂം തികയാതെ വരുമോ?', [('A', 'wide', 'ദിനേശേ, കൂട്ടുകാർ ഒന്നിച്ച് പോകുമ്പോൾ റൂം തികയില്ലേ?'), ('V', 'V', 'ഷീബേ, എങ്ങനെയാണ് ബെഡ്റൂം ക്രമീകരിക്കുക?'), ('A', 'A', 'ഓരോ ബോട്ടിനും ബെഡ്റൂം കണക്ക് മാറും.'), ('V', 'wide', 'ഇത് മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു ചോദിക്കൂ.')],
 'റൂം വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='കോളജ് കൂട്ടുകാർ ഒന്നിച്ച് യാത്ര പോകുമ്പോൾ ബെഡ്റൂം കൗണ്ട് വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിനും റൂം കണക്കുകൾ വ്യത്യാസപ്പെടും. ഇത് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക. ഈ റീൽ കൂട്ടുകാരുടെ ഗ്രൂപ്പിലേക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Bedroom counts matter when college friends travel together. Room numbers vary by boat. Always check this on WhatsApp. Share this reel with your college group.',
 cap_mg='College friends yatra pokumbol bedroom count romba mukkiyam. Rooms vary by boat. WhatsApp il chodikku. Share this reel with your college group.')

duo('grd148', 'bachelor_trip', 'B', 'railway', 'ബാച്ചിലർ ട്രിപ്പിൽ സംഗീതം വെക്കാമോ?', [('A', 'wide', 'ദിനേശേ, പാട്ട് വെക്കുന്നതിനെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ഷീബേ, എല്ലാ ബോട്ടിലും ഇത് അനുവദിക്കുമോ?'), ('A', 'A', 'പാട്ട് വെക്കുന്ന നിയമങ്ങൾ ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ഇത് എഴുതി വാങ്ങി വ്യക്തത വരുത്തുക.')],
 'പാട്ട് നിയമങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ബാച്ചിലർ ട്രിപ്പുകളിൽ പാട്ട് വെക്കുന്നതുമായി ബന്ധപ്പെട്ട് പല സംശയങ്ങളും ഉണ്ടാകാറുണ്ട്. എന്നാൽ ഓരോ ബോട്ടിനും ഇതിൽ വ്യത്യസ്ത നിയമങ്ങൾ ആകാം. വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തത വരുത്തുക. ഒപ്പമുള്ള ബാച്ചിലർ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Rules about music on bachelor trips vary by boat. Always check in writing on WhatsApp before going. Send this to your friend who loves music on trips.',
 cap_mg='Music rules on bachelor trips vary by boat. Confirm on WhatsApp. Send this to your friend who loves music on trips.')
