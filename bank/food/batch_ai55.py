# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd261', 'seafood_lover', 'B', 'beach', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന \nസുഹൃത്തിന് ഈ വീഡിയോ അയക്കൂ', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ ഞങ്ങൾക്ക് ചെമ്മീനും ഞണ്ടും വേണം, അത് മെനുവിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'ദിവ്യേ, സാധാരണ മെനുവിൽ ഇവ ഉണ്ടാകില്ല, പക്ഷേ നിങ്ങൾക്ക് ഇത് പ്രത്യേകം ആവശ്യപ്പെടാം.'), ('A', 'A', 'അതിന് നമ്മൾ എക്സ്ട്രാ എന്തെങ്കിലും ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'നിങ്ങളുടെ ആവശ്യം നേരത്തെ പറഞ്ഞാൽ അവർ അത് വാങ്ങി തയാറാക്കി തരും.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ വേണമെന്ന് വാട്സ്ആപ്പിൽ എഴുതി നൽകുന്നത് കൺഫ്യൂഷൻ ഒഴിവാക്കും.'), ('A', 'wide', 'സീഫുഡ് കഴിക്കാൻ ആഗ്രഹമുള്ള എന്റെ സുഹൃത്തിന് ഇത് ഉപകാരപ്പെടും.')],
 'ഈ വിവരം \nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ സ്പെഷ്യൽ കടൽ വിഭവങ്ങൾ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? ഈ വീഡിയോ നിങ്ങളുടെ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want special seafood on your houseboat trip? Share this video with your friend who is planning a trip to Alleppey.',
 cap_mg='Houseboat-il special seafood venamenkil ee video nungallude aa koottukaaranu ayachu kodukkoo.')

