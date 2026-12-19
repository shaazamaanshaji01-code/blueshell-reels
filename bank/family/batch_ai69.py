# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd291', 'joint_family', 'A', 'canal', 'വലിയ കുടുംബം ഒരേ\nബോട്ടിൽ പോകണോ?\nഈ ടിപ്പ് അറിയൂ', [('A', 'wide', 'സുനിലേ, വലിയ കുടുംബത്തിന് ഒരേ ബോട്ട് മതിയോ?'), ('V', 'V', 'പ്രിയേ, അംഗങ്ങളുടെ എണ്ണത്തിനനുസരിച്ച് ബെഡ്റൂം വേണം.'), ('A', 'A', 'അത് എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('V', 'wide', 'ബെഡ്റൂം കൗണ്ടും ലിമിറ്റും വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'V', 'എല്ലാം എഴുതി വാങ്ങി കൺഫേം ചെയ്യുക.'), ('A', 'wide', 'ഞങ്ങൾ ഇത്തവണ ഇത് നോക്കാം.')],
 'വലിയ കുടുംബ യാത്ര\nഎളുപ്പമാക്കാം', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എത്ര ബെഡ്റൂം വേണമെന്ന് മുൻകൂട്ടി ചോദിച്ചറിയുക. വലിയ ഗ്രൂപ്പായി യാത്ര ചെയ്യുമ്പോൾ നിങ്ങൾ എങ്ങനെ പ്ലാൻ ചെയ്യും?',
 cap_en='Traveling with a large family to Alleppey? Check the bedroom count and guest limits in writing before booking. How do you plan group trips?',
 cap_mg='Valiya kutumbathodoppam Alleppey houseboat-il pokumbol ethra bedroom venamennu munkootti chodichariyuka. Valiya group-ayi yathra cheyumbol ningal engane plan cheyum?')

duo('fmt292', 'first_family_trip', 'A', 'houseboat', 'ആദ്യ കുടുംബ യാത്രയിൽ\nശ്രദ്ധിക്കേണ്ട\n3 കാര്യം', [('A', 'wide', 'ബൈജൂ, ആദ്യമായി ഫാമിലിയുമായി പോകുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യം റൂട്ടും ക്രൂയിസിംഗ് സമയവും ചോദിക്കുക.'), ('A', 'A', 'മറ്റെന്താണ് പ്രധാനപ്പെട്ടത്?'), ('V', 'wide', 'ഭക്ഷണ മെനുവും എസി സമയവും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഇനി യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിക്കാം.')],
 'ആദ്യ യാത്ര\nആശ്വാസകരമാക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ റൂട്ട്, ക്രൂയിസിംഗ് സമയം, മെനു എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ആദ്യ യാത്രയിൽ നിങ്ങൾ എന്തൊക്കെയാണ് ചോദിക്കാറുള്ളത്?',
 cap_en='First time family houseboat trip in Alleppey? Ask for route, cruising hours, and menu details in writing on WhatsApp. What do you always ask before booking?',
 cap_mg='Aadhyamayi kutumbathodoppam Alleppey houseboat yathra cheyumbol route, cruising samayam, menu enniva WhatsApp-il ezhuthi vanguka. Aadhya yathrayil ningal enthokkeyanu chodikarullathu?')
