# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd090', 'lake_vs_canal', 'B', 'canal', 'വലിയ കായലും തോടും ഒരുപോലെ കാണാമോ?\nഇതാ സത്യം.', [('A', 'wide', 'സുനിലേ, വലിയ കായൽ മാത്രമാണ് കാണുന്നത്.'), ('V', 'V', 'പ്രിയേ, തോടുകളിലൂടെ പോകാൻ പറ്റില്ലേ?'), ('A', 'A', 'അത് ബോട്ടിന്റെ വലുപ്പത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('V', 'wide', 'ഏതൊക്കെ ഏരിയകൾ കവർ ചെയ്യും എന്ന് ചോദിക്കുക.')],
 'കായലും തോടും\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലാണോ അതോ ചെറിയ തോടുകളാണോ നിങ്ങളുടെ ബോട്ട് കയറുന്നത് എന്ന് ഉറപ്പില്ല. ബുക്കിംഗിന് മുൻപ് റൂട്ട് മാപ്പ് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Not all boats go through narrow canals. Always ask which areas the trip will cover before finalizing.',
 cap_mg='എല്ലാ ബോട്ടുകളും ചെറിയ തോടുകളിലൂടെ പോകാറില്ല. കായലാണോ തോടാണോ റൂട്ടിലുള്ളത് എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')

duo('rtd091', 'village_life', 'B', 'veranda', 'നാട്ടിൻപുറം കാണാൻ റൂട്ട് പ്രധാനമാണ്.\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ബാലാ, ഗ്രാമ കാഴ്ചകൾ കിട്ടുന്നില്ല.'), ('V', 'V', 'ശാന്തേ, എവിടെയാണ് പ്രശ്നം?'), ('A', 'A', 'റൂട്ട് സെലക്ട് ചെയ്തതിൽ.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് വാട്സാപ്പിൽ വാങ്ങുക.')],
 'നാട്ടിൻപുറം കാണാൻ\nറൂട്ട് ചോദിക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറത്തെ കാഴ്ചകൾ ആസ്വദിക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ റൂട്ട് വളരെ പ്രധാനമാണ്. ഏത് വഴിയാണ് പോകുന്നതെന്ന് എഴുതി വാങ്ങുക.',
 cap_en='If you want to see village life, the route is key. Get the details in writing.',
 cap_mg='ഗ്രാമ കാഴ്ചകൾ കാണാൻ ആഗ്രഹിക്കുന്നുണ്ടെങ്കിൽ ഏത് റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')

duo('rtd092', 'first_timer_route', 'A', 'railway', 'മഴക്കാലത്ത് റൂട്ട് മാറാം.\nഅറിയേണ്ട ഒന്ന്.', [('A', 'wide', 'ദിനേശേ, റൂട്ട് പെട്ടെന്ന് മാറി.'), ('V', 'V', 'ഷീബേ, എന്തുകൊണ്ടാണ് ഇങ്ങനെ?'), ('A', 'A', 'സർക്കാർ നിയമങ്ങളും വെള്ളത്തിന്റെ തോതും കാരണം.'), ('V', 'wide', 'റൂട്ട് മാറ്റങ്ങളെക്കുറിച്ച് ചോദിച്ചറിയുക.')],
 'മഴക്കാലത്ത് റൂട്ട്\nമാറിവരാം', topics.CTAS['route'][0], theme='new',
 cap_ml='മഴക്കാലത്തോ ബോട്ട് വള്ളംകളി ദിവസങ്ങളിലോ റൂട്ടിൽ മാറ്റങ്ങൾ വരാം. ഇത് മുൻകൂട്ടി ചോദിക്കുന്നത് യാത്ര എളുപ്പമാക്കും.',
 cap_en='Monsoon or boat race days can change routes completely. Always check beforehand.',
 cap_mg='മഴക്കാലത്തും വള്ളംകളി ദിവസങ്ങളിലും റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്. ഇത് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')

