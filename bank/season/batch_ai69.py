# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd330', 'festival_seeker', 'A', 'jetty', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട്:\nഇക്കാര്യം അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'അജ്മലേ, ഓണം അവധിക്ക് ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, കിട്ടും, പക്ഷേ ഓണം സീസണിൽ കായലിൽ വലിയ തിരക്ക് വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'റൂട്ടിലോ സമയത്തിലോ എന്തെങ്കിലും മാറ്റം വരുമോ?'), ('V', 'wide', 'തിരക്ക് കാരണം ചിലപ്പോൾ റൂട്ടുകളിൽ മാറ്റം വന്നേക്കാം.'), ('V', 'V', 'കൃത്യമായ റൂട്ടും സമയവും ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അതറിയാതെ പോയാൽ പണി കിട്ടുമായിരുന്നു!')],
 'ഓണം യാത്ര\nനേരത്തെ ചോദിക്കാം', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഓണം അവധിക്ക് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. തിരക്ക് കാരണം റൂട്ടുകളിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട്. എല്ലാം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Those planning a houseboat trip during Onam holidays should keep this in mind. Routes might change due to the rush. Ask everything in advance.',
 cap_mg='Onam avadhiku houseboat yathra plan cheyyunnavar ee karyangal sradhikkanam. Thirakku karanam routukalil mattam varan sadhyathayundu. Ellam munkootti chodichu manassilakkoo.')

duo('snd331', 'long_weekend', 'B', 'office', 'നെഹ്റു ട്രോഫി കാണാൻ\nപോകുന്നവർ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആലപ്പുഴയിൽ പോകുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ഓഗസ്റ്റിലെ രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ വള്ളംകളി നടക്കാറുള്ളത്.'), ('A', 'A', 'തീയതി മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'അതെ, ചില വർഷങ്ങളിൽ തീയതി മാറാറുണ്ട്, അതുകൊണ്ട് ഔദ്യോഗിക അറിയിപ്പ് നോക്കണം.'), ('V', 'V', 'നൂറ് അടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ അന്ന് കാണാൻ പറ്റും.'), ('A', 'wide', 'തീയതി ഉറപ്പിച്ചിട്ട് വേണം ഇനി വണ്ടി ബുക്ക് ചെയ്യാൻ.')],
 'വള്ളംകളി തീയതി\nഉറപ്പാക്കി യാത്ര തിരിക്കാം', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആഗ്രഹമുണ്ടോ? തീയതികൾ മാറാൻ സാധ്യതയുള്ളതിനാൽ ഔദ്യോഗിക അറിയിപ്പ് ശ്രദ്ധിക്കുക. ഓഗസ്റ്റ് മാസത്തിലെ ആവേശം നേരിട്ട് കാണാം.',
 cap_en='Want to see the Nehru Trophy Boat Race? Check for official date announcements as they can change. Experience the excitement of August in person.',
 cap_mg='Nehru Trophy vallamkali kanan agrahamundo? Dates maran sadhyathayullathinal official announcement sradhikku. August masathe avesham nerittu kanam.')
