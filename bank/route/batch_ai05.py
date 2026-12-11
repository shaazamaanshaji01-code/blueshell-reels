# route: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd019', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കാണണം.\nതോട് ഇഷ്ടം.\nഇരുവടക്കും കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, വലിയ കായലും ചെറിയ തോടും ഒരേ ദിവസം കാണാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, അത് റെക്കർട്ടിന് ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'എന്തൊക്കെ ഉൾപ്പെടും എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'താൽക്കാലിക മാറ്റങ്ങൾ അറിയാം.')],
 'ആവശ്യങ്ങൾ\nപറയൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായലും തോടും ഒരേ സമയം കാണാൻ റെക്കർട്ടിന് ആശ്രയിച്ചിരിക്കുന്നു. ഏത് മേഖലകൾ ഉൾപ്പെടും എന്ന് ഓപ്പറേറ്ററിനോട് ചോദിക്കൂ. നിങ്ങളുടെ ആവശ്യങ്ങൾ പറഞ്ഞിട്ടുണ്ടോ?',
 cap_en="Seeing Vembanad lake and canals depends on the operator's route. Ask which areas are included. Have you mentioned your preferences?",
 cap_mg='Vembanad kailum thodum one samaya kannaan rekkertin aashrayichirikunnu. Ethe makkal ulpeдумum operaterindol chodikku. Ninge aavashyakam paranjittundayo?')

duo('rtd020', 'short_time', 'A', 'ferry', 'ഒരു ദിവസം മാത്രം.\nഎല്ലാം കാണാൻ പറ്റുമോ?\nഇല്ല.', [('A', 'wide', 'ടോണീ, ഒരു ദിവസം മാത്രം സമയമുണ്ട്.'), ('V', 'V', 'മീരേ, എല്ലാ മേഖലയും കാണാൻ പറ്റില്ല.'), ('A', 'A', 'പ്രധാന മേഖലകൾ തിരഞ്ഞെടുക്കൂ.'), ('V', 'wide', 'പ്രധാന കാഴ്ചകൾ മാത്രം.')],
 'പ്രധാനം\nതിരൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഒരു ദിവസം മാത്രം സമയമുണ്ടെങ്കിൽ എല്ലാ മേഖലയും കാണാൻ പറ്റില്ല. പ്രധാന മേഖലകൾ തിരഞ്ഞെടുത്ത് റൂട്ട് ചെയ്യൂ. നിങ്ങൾക്ക് ഏത് കാഴ്ചയാണ് പ്രധാനം?',
 cap_en='If you have only one day, you cannot see all areas. Choose key areas and plan the route. Which view is important for you?',
 cap_mg='One day matram samayam undenkil ellaaaa makkalum kannaan pattilla. Pradhana makkal thiranjeduth route cheyyu. Ninge etha kazhcha pradhana?')

duo('rtd021', 'lake_vs_canal', 'A', 'balcony', 'മഴക്കാലത്ത് റൂട്ട്\nപൂർണ്ണമായും മാറാം.\nപ്ലാൻ മാറ്റണം.', [('A', 'wide', 'വിവേക്, മഴക്കാലത്ത് റൂട്ട് മാറുമോ?'), ('V', 'V', 'അമ്മൂ, ജലനിരപ്പ് കാരണം മാറാം.'), ('A', 'A', 'തിരുത്തൽ നിയമങ്ങൾ പരിശോധിക്കൂ.'), ('V', 'wide', 'ലാസ്റ്റ് മിൻറ് മാറ്റങ്ങളാകാം.')],
 'ലാസ്റ്റ് മിൻറ്\nചോദിക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='മഴക്കാലത്ത് ജലനിരപ്പ് കാരണം റൂട്ട് മാറാം. തിരുത്തൽ നിയമങ്ങൾ പരിശോധിക്കുക. ലാസ്റ്റ് മിൻറ് മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ട്. നിങ്ങൾക്ക് റൂട്ട് അറിയാമോ?',
 cap_en='In monsoon, routes may change due to water levels. Check amendment rules. Last-minute changes are possible. Do you know your route?',
 cap_mg='Mazhakaalam jalaripp kaaranum route maaram. Thiruthal niyamangal parishochichkku. Last minute maangal viraan saadhya thayundo. Ninge route ariyamo?')

duo('rtt022', 'first_timer_route', 'A', 'home', '3 കാര്യം: റൂട്ട്\nചോദിക്കുമ്പോൾ അറിയാൻ.\nമറക്കരുത്.', [('A', 'wide', 'അരുണേ, എന്തൊക്കെ ഉൾപ്പെടും എന്ന് ചോദിക്കൂ.'), ('V', 'V', 'സ്നേഹേ, രാത്രി എവിടെ നിൽക്കും?'), ('A', 'A', 'സീസണിൽ മാറ്റം ഉണ്ടോ?'), ('V', 'wide', 'എല്ലാം വാട്ട്സാപ്പിൽ കിട്ടും.')],
 '3 ചോദ്യം\nമറക്കരുത്', topics.CTAS['route'][0], theme='tip',
 cap_ml='റൂട്ട് ചോദിക്കുമ്പോൾ 3 കാര്യം രേഖപ്പെടുത്തുക: മേഖലകൾ, രാത്രി സ്ഥാനം, സീസണൽ മാറ്റങ്ങൾ. എല്ലാം വാട്ട്സാപ്പിൽ ടെക്സ്റ്റ് ആക്കൂ. നിങ്ങൾ ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='When asking for a route, note 3 things: areas, night stop, seasonal changes. Get all in WhatsApp text. Have you asked yet?',
 cap_mg='Route chodikumbu 3 kariya rekhappeduth: makkal, raathri sthanam, seasonal maangal. Ellaaa WhatsAppil text aakku. Ninge chodikittundo?')

