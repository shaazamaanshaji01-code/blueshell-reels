# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd125', 'big_gang', 'B', 'houseboat', 'വലിയ സംഘം കയറുമ്പോൾ എത്ര പേർ?', [('A', 'wide', 'ബൈജൂ, ഒരു ബോട്ട് എത്ര പേരെ എടുക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'ആളുകൾ കൂടുന്നെങ്കിൽ ചോദിച്ചുറപ്പിക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കണ്ട.')],
 'സംഘം വലുതാണെങ്കിൽ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ സംഘമായി യാത്ര പോകുമ്പോൾ ബോട്ടിന്റെ ശേഷി അറിയേണ്ടത് അത്യാവശ്യമാണ്. ആളെണ്ണം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Knowing boat capacity is essential for large groups. Always ask clearly about guest limits. Send this to your friends planning a trip.',
 cap_mg='Valiya sanghamayi yatra pokumbol boatinte sheshi ariyanathu atyaharamanu. Alennam krithyamayi chodichu manassilakkuka. Ee vivaram kuttukarkku ayachu kodukku.')

duo('grd128', 'office_friends', 'B', 'office', 'ഓഫീസ് ട്രിപ്പിൽ റൂം തികയുമോ?', [('A', 'wide', 'രാഹുലേ, വലിയ ടീം പോകുമ്പോൾ റൂം പോരാതെ വരുമോ?'), ('V', 'V', 'നേഹേ, ഓവർനൈറ്റ് സ്റ്റേയ്ക്ക് ബെഡ്റൂം നോക്കണം.'), ('A', 'A', 'ബോട്ട് അനുസരിച്ച് റൂം കൗണ്ട് മാറും.'), ('V', 'wide', 'ആദ്യം തന്നെ ചോദിച്ചു ഉറപ്പിക്കൂ.')],
 'റൂം വിവരങ്ങൾ\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് കൂട്ടായ്മയിൽ രാത്രി താമസത്തിന് ബെഡ്റൂം തികയുമോ എന്ന് നോക്കണം. ബോട്ടിന്റെ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വീഡിയോ കൊലീഗിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check if bedrooms are enough for overnight office trips. Ask for boat details in advance. Send this video to your colleague.',
 cap_mg='Office kootaymayil rathri thamasathinu bedroom thikayumo ennu nokkanam. Boatinte vivarangal munkutti chodichariyuka. Ee video colleagueinu ayachu kodukku.')

duo('grd129', 'big_gang', 'A', 'jetty', 'രണ്ട് ബോട്ട് വേണമെങ്കിൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'അജ്മലേ, ആളുകൾ കൂടുതൽ ഉള്ളപ്പോൾ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഫാത്തിമാ, ഒരു ബോട്ട് മതിയോ അതോ രണ്ട് വേണോ?'), ('A', 'A', 'ബോട്ട് ഓപ്പറേറ്ററോട് ഇത് ചോദിക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'രണ്ട് ബോട്ട്\nവേണമെങ്കിൽ ചോദിക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ സംഘത്തിന് ഒരു ബോട്ട് മതിയോ എന്ന് എങ്ങനെ അറിയാം? ആവശ്യാനുസരണം ബോട്ട് കൂട്ടുന്നതിനെക്കുറിച്ച് ചോദിക്കുക. ഈ വിവരം ഗ്രൂപ്പിൽ ഷെയർ ചെയ്യൂ.',
 cap_en='How to know if one boat is enough for a large group? Ask about arranging extra boats if needed. Share this in your group.',
 cap_mg='Valiya sanghathinu oru boat matiyo ennu engane ariyam? Avashyanusaranam boat kootunathinekurichu chodikkuka. Ee vivaram grouppil share cheyyu.')
