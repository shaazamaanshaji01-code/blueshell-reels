# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd171', 'short_time', 'A', 'office', 'ആലപ്പുഴ പോകുന്ന നിങ്ങളുടെ\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, ബോട്ട് ഏത് വഴി പോകുമെന്ന് നേരത്തെ ചോദിക്കാത്തത് വലിയ നഷ്ടമാകും.'), ('V', 'V', 'നേഹേ, അതെന്താ, എല്ലാ ബോട്ടും ഒരേ വഴിയല്ലേ പോകുന്നത്?'), ('A', 'A', 'അല്ല, കാലാവസ്ഥയും സമയവും അനുസരിച്ച് റൂട്ടുകൾ മാറിക്കൊണ്ടിരിക്കും.'), ('V', 'wide', 'പോകുന്ന സ്ഥലങ്ങൾ വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങാൻ പറയൂ.')],
 'യാത്ര പോകുന്ന\nസുഹൃത്തിന് അയക്കൂ.', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്കായി ഒരു പ്രധാന അറിവ്. റൂട്ട് നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കാൻ അവരോട് പറയൂ. ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='A must-know tip for your friend planning an Alleppey trip. Tell them to confirm the route in writing before starting. Send this to them.',
 cap_mg='Alleppey trip plan cheyyunna suhruthinu ee video ayachu kodukkoo. Route munkootti chodichu manassilakkan parayoo.')

duo('rtd172', 'photo_route', 'A', 'sunset', 'നല്ല ഫോട്ടോസ് എടുക്കാൻ\nപറ്റിയ റൂട്ട് ഏതാണ്?', [('A', 'wide', 'ലിജോ, സൂര്യാസ്തമയവും നല്ല കാഴ്ചകളും കിട്ടുന്ന റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കും?'), ('V', 'V', 'രശ്മീ, വെമ്പനാട് കായലിലെ കാഴ്ചകളും ചെറിയ തോടുകളിലെ ഭംഗിയും ഇതിനായി നോക്കാം.'), ('A', 'A', 'സീസൺ അനുസരിച്ച് കാഴ്ചകളിൽ മാറ്റം വരാമെന്ന് ഓർക്കണം.'), ('V', 'wide', 'ഏതൊക്കെ സ്പോട്ടുകൾ കവർ ചെയ്യുമെന്ന് കൃത്യമായി ചോദിക്കണം.')],
 'കാഴ്ചകൾ\nഉറപ്പാക്കാം.', topics.CTAS['route'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ നല്ല ഫോട്ടോകളും വീഡിയോകളും എടുക്കാൻ പറ്റിയ റൂട്ട് ഏതാണെന്ന് അറിയണോ? സീസൺ അനുസരിച്ച് റൂട്ടുകൾ മാറാം. കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en='Looking for the best photo spots in Alleppey? Routes change with the season, so ask which spots are covered. Watch for tips.',
 cap_mg='Alleppeyil nalla photos edukkan pattiya route ethannu ariyanamo? Season anusarichu route maarum. Ee video kaanoo.')
