# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd265', 'big_group_booking', 'B', 'home', 'ബോട്ട് നിങ്ങൾക്ക് മാത്രമാണോ?\nബുക്ക് ചെയ്യും മുൻപ് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ 10 പേരുണ്ട്, ആ ബോട്ട് ഞങ്ങൾക്ക് മാത്രമായി കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, അത് പ്രൈവറ്റ് ബോട്ട് ആണോ അതോ ഷെയർഡ് ആണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഷെയർഡ് ബോട്ട് എന്ന് പറഞ്ഞാൽ എന്താണ്?'), ('V', 'wide', 'മറ്റു ഗ്രൂപ്പുകാരും നിങ്ങളോടൊപ്പം ആ ബോട്ടിൽ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമാണെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'അത് നന്നായി, അല്ലെങ്കിൽ ലാസ്റ്റ് മിനിറ്റിൽ ബുദ്ധിമുട്ടാകും.')],
 'പ്രൈവറ്റ് ബോട്ട് ആണെന്ന്\nഉറപ്പ് വരുത്തുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ഒരു ബോട്ട് വേണോ? ഷെയർഡ് ആണോ പ്രൈവറ്റ് ആണോ എന്ന് നേരത്തെ ചോദിക്കണം. ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്കായി ഇതാ ചില ടിപ്സ്.',
 cap_en='Planning a trip with a big group? Confirm if the houseboat is private or shared before paying. Check out our tips for more.',
 cap_mg='Big group aayi Alleppey varunnavar ithu sradhikkuka. Private boat aano ennu munpe chodikkuka. Kooduthal ariyan thazhe vayikkuka.')

duo('ckd266', 'online_booker', 'B', 'home', 'ഈ വീഡിയോ\nപ്രവാസിയായ സഹോദരന് അയക്കൂ', [('A', 'wide', 'അരുണേ, നാട്ടിൽ വരുമ്പോൾ ഒരു ബോട്ട് ബുക്ക് ചെയ്യണം, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, അഡ്വാൻസ് അയക്കുന്നതിന് മുൻപ് റിസീറ്റ് ചോദിക്കണം.'), ('A', 'A', 'അത് നിർബന്ധമാണോ? നേരിട്ട് പണം കൊടുത്താൽ പോരെ?'), ('V', 'wide', 'ആർക്കാണ് പണം അയക്കുന്നത് എന്നും റിസീറ്റും കയ്യിൽ ഉണ്ടാവണം.'), ('V', 'V', 'ക്യാൻസലേഷൻ നിയമങ്ങളും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഗൾഫിലുള്ള ഇക്കയോടും ഇത് പറയാം.')],
 'നാട്ടിൽ വരാനിരിക്കുന്ന\nപ്രവാസിക്ക് അയക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='നാട്ടിൽ അവധിക്ക് വരുമ്പോൾ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി ഈ വീഡിയോ. ബുക്കിംഗിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വീഡിയോ പ്രവാസിയായ സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Planning an Alleppey trip during your vacation? Here are some booking tips for NRIs. Send this to someone coming home soon.',
 cap_mg='Nattil varumbol Alleppey yathra plan cheyyunundo? Booking sradhikkanam. Ithu nattil varanirikkunna koottukaaranu ayachu kodukkoo.')

