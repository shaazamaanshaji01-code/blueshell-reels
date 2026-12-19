# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd287', 'first_family_trip', 'B', 'houseboat', 'ആദ്യ കുടുംബ യാത്രയിൽ ഇത് അറിയൂ', [('A', 'wide', 'ബൈജൂ, ആദ്യ കുടുംബ യാത്രയിൽ ഇത് അറിയൂ'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'A', 'പറഞ്ഞ സമയങ്ങൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'റൂട്ടും സമയവും ദിവസത്തിനനുസരിച്ച് മാറാറുണ്ട്.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും കൃത്യമായി ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ എല്ലാം വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കാം.')],
 'ആദ്യ യാത്രയ്ക്ക് മുൻപ്\nവാട്സാപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം? റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ. ആദ്യമായി പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning your first family houseboat trip? Always get details in writing on WhatsApp. Send this to a friend taking their first trip.',
 cap_mg='Aadhyamayi kutumbathodoppam houseboat-il pokumbol entokke chodikanam? Route-um samayavum WhatsApp-il chodichurappikku. Aadhyamayi pokunna friend-kku ithu ayachu kodukku.')
