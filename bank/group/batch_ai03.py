# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd014', 'big_gang', 'A', 'jetty', 'പത്ത് പേർ കൂടിയാൽ ഒരു ബോട്ട് മതിയോ?', [('A', 'wide', 'അജ്മലേ, കൂടുതൽ ആളുകൾ വരുമ്പോൾ സംശയമാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എങ്ങനെയാണ് ഇത് കൃത്യമായി അറിയുക?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആളുകളുടെ എണ്ണം മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കൂ.')],
 'വലിയ സംഘമാണെങ്കിൽ\nവ്യക്തത വരുത്തുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പായി യാത്ര പോകുമ്പോൾ ബോട്ടിന്റെ ശേഷിയെക്കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. എണ്ണം കൂടുമ്പോൾ ഒരു ബോട്ട് പോരെന്ന് വരാം. നിങ്ങളുടെ സംഘത്തിന് എത്ര പേർക്ക് കയറാം?',
 cap_en='When planning a large group trip, always confirm the passenger capacity beforehand. Not all boats can accommodate everyone comfortably. How big is your travel group?',
 cap_mg='Valiya group ayi yatra pokumbol boatinte seshikkurichu chadhichu manasilakkanam. Ennam koodumbol oru boat porennu varam. Ningalude sangathinu ethra perkku kayaram?')

duo('grd015', 'college_friends', 'A', 'houseboat', 'യാത്രയ്ക്കിടയിൽ ആളെണ്ണം കൂടിയാലോ?', [('A', 'wide', 'ബൈജൂ, സുഹൃത്തുക്കൾ പെട്ടെന്ന് കൂടുമ്പോൾ പ്രശ്നമാകും.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് ബുക്കിംഗിനെ ബാധിക്കുമോ?'), ('A', 'A', 'ആളുകൾ കൂടിയാൽ മുൻകൂട്ടി പറയണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിച്ചുറപ്പിക്കൂ.')],
 'ആളുകൾ മാറുമ്പോൾ\nഉടൻ വിവരം പറയുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് ഗ്രൂപ്പിലെ അംഗങ്ങളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ അത് മുൻകൂട്ടി അറിയിക്കുന്നത് നല്ലതാണ്. എന്തെങ്കിലും വ്യത്യാസങ്ങൾ ഉണ്ടോ എന്ന് ചോദിച്ചറിയുക. നിങ്ങളുടെ കൂട്ടത്തിൽ ആരെങ്കിലും ഇങ്ങനെ ചെയ്യാറുണ്ടോ?',
 cap_en='If the number of people changes just before the trip, inform in advance. Clarify all details regarding guest limits. Does anyone in your gang do this often?',
 cap_mg='Yatraykku thottamubu groupile angagalude ennathil mattam vannalathu munkooti ariyikkunnathu nallathanu. Engilum vyathyasangal undo ennu chodichariyuka. Ningalude koottathil arengilum ingane cheyyarundo?')

duo('grd018', 'girls_trip', 'A', 'balcony', 'രണ്ട് ബോട്ട് ആവശ്യമായി വരുമ്പോൾ?', [('A', 'wide', 'വിവേക്, വലിയ സംഘം യാത്ര ചെയ്യുമ്പോൾ സംശയമാണ്.'), ('V', 'V', 'അമ്മൂ, ഒരു ബോട്ട് മതിയോ എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'ആളുകളുടെ എണ്ണം അനുസരിച്ച് ബോട്ട് മാറും.'), ('V', 'wide', 'വ്യക്തത വരുത്താൻ വാട്സാപ്പ് ഉപയോഗിക്കൂ.')],
 'ആളുകൾ കൂടുമ്പോൾ\nരണ്ട് ബോട്ട് നോക്കാം', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ കൂട്ടമായി പോകുമ്പോൾ ഒറ്റ ബോട്ട് ധാരാളമാണോ അതോ രണ്ട് ബോട്ട് വേണോ എന്ന് പരിശോധിക്കണം. യാത്ര സുഖകരമാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ കൂട്ടുകാരികളിൽ യാത്ര ഇഷ്ടപ്പെടുന്ന ആരെങ്കിലും ഉണ്ടോ?',
 cap_en='When travelling in a very large group, check if one boat is enough or if two are needed. This makes the trip comfortable. Do you have friends who love travelling?',
 cap_mg='Valiya koottamayi pokumbol otta boat dharalamano atho rendu boat venno ennu parisodhikkanam. Yatra sukhakaramakkan ithu sahayikkum. Ningalude koottukaril yatra ishtappedaunna arengilum undo?')
