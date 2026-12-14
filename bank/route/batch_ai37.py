# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd155', 'village_life', 'B', 'canal', 'കടലിനേക്കാൾ താഴെയുള്ള പാടങ്ങൾ\nകാണാൻ ഏത് റൂട്ട് വേണം?', [('A', 'wide', 'സുനിലേ, കുട്ടനാട്ടിലെ താഴ്ന്ന പാടശേഖരങ്ങൾ കാണാൻ പ്രത്യേക റൂട്ടുണ്ടോ?'), ('V', 'V', 'പ്രിയേ, ഉണ്ട് പക്ഷേ വെള്ളത്തിന്റെ അളവും നിയന്ത്രണങ്ങളും അനുസരിച്ച് മാറ്റം വരാം.'), ('A', 'A', 'സീസൺ അനുസരിച്ചും വള്ളംകളി ദിവസങ്ങളിലും റൂട്ടുകളിൽ മാറ്റമുണ്ടാകും.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ ചോദിക്കണം.')],
 'റൂട്ട് മാറ്റങ്ങൾ\nനേരത്തെ അറിയുക', topics.CTAS['route'][0], theme='new',
 cap_ml='കടൽ നിരപ്പിനേക്കാൾ താഴെ കൃഷി ചെയ്യുന്ന കുട്ടനാടൻ പാടങ്ങൾ കാണണോ? കാലാവസ്ഥയും നിയന്ത്രണങ്ങളും അനുസരിച്ച് റൂട്ടിൽ മാറ്റം വരാം. ഇത് മുൻകൂട്ടി ചോദിക്കണം.',
 cap_en='Want to see the famous below-sea-level farming in Kuttanad? Route availability depends on water levels and seasons, so ask before you book.',
 cap_mg='Kadal nirappinekkal thazheyulla paadangal kaanan Alleppey houseboat route mumpu chodikkanam. Monsoon samayathu route maaraan sadhyathayundu.')

duo('rtd156', 'first_timer_route', 'B', 'home', 'യാത്ര പോകാൻ റെഡിയാണോ?\nറൂട്ട് ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'അരുണേ, നല്ലൊരു ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നുണ്ട് പക്ഷെ റൂട്ട് എങ്ങനെയാണെന്ന് അറിയില്ല.'), ('V', 'V', 'സ്നേഹേ, റൂട്ടുകൾ ഫിക്സഡ് അല്ലെന്ന് ആദ്യം മനസ്സിലാക്കണം അത് മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'A', 'ഏതൊക്കെ സ്ഥലങ്ങൾ കാണിക്കുമെന്ന് വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'യാത്ര പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'യാത്ര പോകുന്ന കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിലേക്ക് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യം ശ്രദ്ധിക്കൂ. ഹൗസ്ബോട്ട് റൂട്ടുകൾ മാറാൻ സാധ്യതയുള്ളതിനാൽ അത് നേരത്തെ ചോദിക്കണം. ഇത് നിങ്ങളുടെ കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Planning an Alleppey trip? Remember that houseboat routes are not fixed. Always get the route details in writing. Send this to your travel partner.',
 cap_mg='Alleppey trip plan cheyyunnavar ithu sradhikkoo. Houseboat route eppozhum orupole aayirikkilla. Ithu ningalude koottukaaranu ayachu kodukkoo.')
