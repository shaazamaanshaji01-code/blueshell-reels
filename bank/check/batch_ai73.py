# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd335', 'burned_before', 'A', 'office', 'ഫോട്ടോയിൽ കണ്ട ബോട്ട് അല്ലെങ്കിലോ? \nവീഡിയോ ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'രാഹുലേ, കഴിഞ്ഞ തവണ ബുക്ക് ചെയ്തപ്പോൾ കണ്ട ഫോട്ടോ അല്ലായിരുന്നു നേരിട്ട് ചെന്നപ്പോൾ.'), ('V', 'V', 'നേഹേ, പഴയ ഫോട്ടോകൾ കണ്ട് പറ്റിക്കപ്പെടാതിരിക്കാൻ ഒരു എളുപ്പവഴിയുണ്ട്.'), ('A', 'A', 'അതെന്താണ്? നേരിട്ട് പോയി കാണാൻ പറ്റില്ലല്ലോ.'), ('V', 'wide', 'ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ അവസ്ഥ കാണിക്കുന്ന ഒരു ലേറ്റസ്റ്റ് വീഡിയോയും ചോദിക്കണം.'), ('V', 'V', 'ബാത്റൂമും ബെഡ്റൂമും വൃത്തിയുള്ളതാണോ എന്ന് ആ വീഡിയോ നോക്കി ഉറപ്പിക്കാം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, പുതിയ വീഡിയോ കണ്ടാൽ പിന്നെ പേടിക്കണ്ടല്ലോ.')],
 'ലേറ്റസ്റ്റ് വീഡിയോ \nനിർബന്ധമായും ചോദിക്കൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെറും ഫോട്ടോകൾ മാത്രം വിശ്വസിക്കരുത്. ബോട്ടിന്റെ പേരും ഇപ്പോഴത്തെ അവസ്ഥ വ്യക്തമാക്കുന്ന ഒരു ചെറിയ വീഡിയോയും ആവശ്യപ്പെടുക. ബാത്റൂം, ബെഡ്റൂം എന്നിവയുടെ വൃത്തി ഇതിലൂടെ ഉറപ്പാക്കാം. നിങ്ങൾ ഇതുപോലെ വീഡിയോ ചോദിക്കാറുണ്ടോ?',
 cap_en="Don't rely just on photos when booking a houseboat in Alleppey. Always ask for the boat's name and a recent video showing the current condition of the bedrooms and bathrooms. This helps avoid surprises on the day of travel. Have you ever asked for a boat video?",
 cap_mg='Houseboat booking-nu munpu verum photo maathram nokkaruthe. Boat-inte perum lates video-yum chodikkaam. Bathroom, bedroom വൃത്തി check cheyyaan ithu nallathaanu. Ningal video chodikkaarundo?')
