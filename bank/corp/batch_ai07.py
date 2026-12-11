# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd025', 'startup_team', 'A', 'hotellobby', 'സ്റ്റാർട്ടപ്പ് ടീം യാത്ര പോകുന്നുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ആളുകളുടെ എണ്ണം കൃത്യമാണോ?'), ('V', 'V', 'നീതൂ, ആദ്യം ഹെഡ്കൗണ്ട് ഉറപ്പാക്കണം.'), ('A', 'A', 'ഭക്ഷണത്തിന്റെ ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് എല്ലാ കാര്യങ്ങളും സംസാരിക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nയാത്ര എളുപ്പമാക്കും', topics.CTAS['corp'][0], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് ടീമിനൊപ്പം യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണവും ഭക്ഷണ ആവശ്യങ്ങളും കൃത്യമായി മുൻകൂട്ടി അറിയിക്കണം. ഇത് ബോട്ട് യാത്ര കൂടുതൽ സുഗമമാക്കും. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിൽ എത്ര പേരുണ്ട്?',
 cap_en='For a startup team trip, always confirm the exact headcount and food requirements in advance. This ensures a smooth trip for everyone. How many members are in your team?',
 cap_mg='Startup teaminovaayi yatra pokumbol aalukalude ennavum bhakshana avashyangalum kshamyamaayi munkootti ariyikkanam. Ith boat yatra kooduthal sugamakkum. Ningalude startupil ethra perundu?')

duo('cpd029', 'hr_planner', 'A', 'veranda', 'ടീം ഔട്ടിംഗ് ബുക്ക് ചെയ്യും മുൻപ്', [('A', 'wide', 'ബാലാ, എസി സമയങ്ങൾ അറിയാമോ?'), ('V', 'V', 'ശാന്തേ, ക്രൂയിസിംഗ് സമയം എത്രയെന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'ചോദിച്ചറിയൂ\nവ്യക്തത നേടൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിനായി ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് എസി സമയങ്ങളും ക്രൂയിസിംഗ് സമയങ്ങളും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം. ഓരോ ബോട്ടിനും ഇത് വ്യത്യാസപ്പെടാം. നിങ്ങൾ ഇതുശ്രദ്ധിച്ചിട്ടുണ്ടോ?',
 cap_en='Before booking a team trip, always ask about AC timings and cruising hours as they vary by boat. Get everything confirmed in writing. Did you check these details before?',
 cap_mg='Team outingkayi boat book cheyum munpu AC timingsum cruising samayavum kshamyamaayi chodhichu manassilakkanam. Oro boatinum ith vyathyasappedaam. Ningal ithu shraddhichittundo?')
