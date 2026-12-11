# school: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd024', 'college_rep', 'A', 'houseboat', 'എണ്ണം മാറിയോ? \nപാനിക് വേണ്ട\nഒരു ട്രിക്ക് ഉണ്ട്', [('A', 'wide', 'ബൈജൂ, അവസാന നിമിഷം എണ്ണം മാറിയാൽ?'), ('V', 'V', 'ലക്ഷ്മീ, എന്ത് ചെയ്യും? ഹെഡ് കൗണ്ട്?'), ('A', 'A', 'വെറും സംസാരം പോരാ, എഴുതി വാങ്ങണം.'), ('V', 'wide', 'വാട്സ്ആപ്പ് സന്ദേശം മതി.')],
 'വാക്കിൽ പറയേണ്ട\nഎഴുതി വാങ്ങണം', topics.CTAS['school'][0], theme='new',
 cap_ml='കോളേജ് ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം അവസാന നിമിഷം മാറാറുണ്ട്. ഇത് കാര്യമായ പ്രശ്നമാകാതിരിക്കാൻ അറിയിക്കൽ മാത്രം മതിയല്ല. ലിഖിതരൂപത്തിൽ അറിയിപ്പ് നൽകുന്നത് ഉചിതമാണ്. നിങ്ങളുടെ ഗ്രൂപ്പ് ഇപ്പോൾ എത്ര പേർ?',
 cap_en='College trip headcounts often change at the last minute. Just informing verbally is not enough. Getting the confirmation in writing is the right move. How many are in your group?',
 cap_mg='College trip-il headcount last minute varayathu. Just informing verbally is not enough. Written confirmation is key. Ninge group ellam ethra veru?')

duo('sct025', 'tuition_centre', 'B', 'ferry', '3 കാര്യം: \nട്യൂഷൻ ട്രിപ്പിന്\nഇത് മറക്കരുത്', [('A', 'wide', 'ടോണീ, ട്യൂഷൻ കേന്ദ്രത്തിന്റെ ട്രിപ്പ് ഇത്.'), ('V', 'V', 'മീരേ, എന്തൊക്കെ ചോദിക്കണം?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റും സമയവും എഴുതി വാങ്ങൂ.'), ('V', 'wide', 'സംശയം ഒഴിവാക്കാൻ ഇത് മതി.')],
 'എഴുതി വാങ്ങിയാൽ\nപ്രശ്നം ഉണ്ടാകില്ല', topics.CTAS['school'][0], theme='tip',
 cap_ml='ട്യൂഷൻ കേന്ദ്രങ്ങൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ബോർഡിങ് പോയിന്റും സമയവും പ്രധാനമാണ്. ഇവ എഴുതി വാങ്ങുന്നത് ആവശ്യമാണ്. നിങ്ങളുടെ കേന്ദ്രത്തിന് ഇത് ഉപയോഗിക്കാൻ പറ്റുമോ?',
 cap_en='Tuition centres planning trips should note three things. Boarding point and timing are vital. Get them in writing. Can your centre use this?',
 cap_mg='Tuition centre trip plan cheyyumbodu 3 things check aakum. Boarding point and timing vital. Writing aakum avashyam. Ninge centre-ku idh useful aano?')

duo('scd026', 'ncc_nss', 'B', 'sunset', 'ഓർഗണൈസർ മാത്രം\nപോരാ\nഇത് ചെയ്യണം', [('A', 'wide', 'ലിജോ, എനിക്ക് മാത്രം അറിയാം എന്ന് കരുതരുത്.'), ('V', 'V', 'രശ്മീ, ഓർഗണൈസർ മാത്രം പോരാ?'), ('A', 'A', 'ഹെഡ് കൗണ്ടും പ്രായവും വേണം.'), ('V', 'wide', 'കുട്ടികളുടെ വിവരങ്ങൾ ശേഖരിക്കണം.')],
 'വിവരങ്ങൾ കിട്ടിയാൽ\nപ്ലാൻ എളുപ്പമാണ്', topics.CTAS['school'][0], theme='new',
 cap_ml='NCC/NSS ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഓർഗണൈസർക്ക് മാത്രം വിവരങ്ങൾ മതിയല്ല. ഹെഡ് കൗണ്ടും പ്രായ വിവരങ്ങളും അറിഞ്ഞേ തീരൂ. ഇത് സമയബന്ധിതമായി ചെയ്യണം. നിങ്ങളുടെ യൂണിറ്റിൽ ഇത് തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en='When planning NCC/NSS trips, the organiser needs more than just their word. Headcount and age details are necessary. Do this timely. Has your unit prepared this?',
 cap_mg='NCC/NSS trip plan cheyyumbodu, organiser-ku maathram vishakka malai. Headcount and age details necessary. Timely cheyyanam. Ninge unit-il idh ready illaylo?')

