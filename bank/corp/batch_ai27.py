# corp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd113', 'startup_team', 'B', 'hotellobby', 'ടീം ഔട്ടിംഗിന് ഏത് ബോട്ടാണ് നല്ലത്?', [('A', 'wide', 'ജെയ്സൺ, ടീം ഔട്ടിംഗിന് ഡേ ക്രൂയിസ് ആണോ ഓവർനൈറ്റ് ആണോ നല്ലത്?'), ('V', 'V', 'നീതൂ, അത് ആളുകളുടെ എണ്ണവും സമയവും അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'കൃത്യമായ എണ്ണവും സമയവും പറഞ്ഞ് വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങുക.'), ('V', 'wide', 'പദ്ധതി വ്യക്തമാണെങ്കിൽ യാത്ര കൂടുതൽ സുഖകരമാകും.')],
 'സമയവും എണ്ണവും\nനോക്കി ബോട്ട് തിരഞ്ഞെടുക്കൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അലപ്പുഴ ബോട്ട് ഹൗസ് അല്ലെങ്കിൽ ഹൗസ്ബോട്ട് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഡേ ക്രൂയിസ് വേണോ അതോ ഓവർനൈറ്റ് വേണോ എന്ന് ആദ്യം തീരുമാനിക്കുക. ആളുകളുടെ എണ്ണവും സമയവും മുൻകൂട്ടി അറിയിച്ച് വിവരങ്ങൾ വാട്സാപ്പിൽ നേടാം. നിങ്ങളുടെ അടുത്ത ടീം ഔട്ടിംഗ് എപ്പോഴാണ്?',
 cap_en='Choosing between a day cruise and overnight stay for your Alleppey houseboat team outing depends on your headcount and timing. Always discuss requirements early on WhatsApp. What is your preferred team cruise duration?',
 cap_mg='Team outing-nu Day cruise aano overnight stay aano vendathu ennathu alukaludey ennam anusarichu theerumanikku. Ithu nadathaan Ningal tayyaraano?')

duo('cpd116', 'hr_planner', 'A', 'office', 'ബോർഡിംഗ് പോയിന്റ് മുൻപേ വാങ്ങണോ?', [('A', 'wide', 'രാഹുലേ, ബോട്ടിലേക്ക് എല്ലാവരും എത്താൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, റിപ്പോർട്ടിംഗ് ടൈമും ലൊക്കേഷനും മുൻപേ ചോദിക്കണം.'), ('A', 'A', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് ഗൂഗിൾ മാപ്പ് വഴി വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'നേരത്തെ എത്തിയാൽ സമയം നഷ്ടപ്പെടാതെ യാത്ര തുടങ്ങാം.')],
 'ബോർഡിംഗ് പോയിന്റ്\nകൃത്യമായി വാങ്ങൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ആരംഭിക്കുന്നതിന് മുൻപ് കൃത്യമായ ബോർഡിംഗ് ലൊക്കേഷൻ വാട്സാപ്പിൽ വാങ്ങി വയ്ക്കുക. വൈകി എത്തുന്നത് ക്രൂയിസിംഗ് സമയത്തെ ബാധിക്കും. നിങ്ങളുടെ ഓഫീസ് എച്ച്ആർ ടീമിന് ഇത് അറിയാമോ?',
 cap_en='Avoid delays on your Alleppey boat house trip by securing the exact boarding point location via WhatsApp prior to arrival. Late arrivals can reduce cruising time. Do you know your boarding location?',
 cap_mg='Houseboat trip samayam nashtapedaathirikkaan exact boarding location WhatsApp-il munpe vaangoo. Ningalude office HR-naayi ithu share cheyyu.')
