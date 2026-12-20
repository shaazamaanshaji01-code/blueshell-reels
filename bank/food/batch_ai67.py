# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd314', 'veg_family', 'A', 'houseboat', 'വെജ് ഫാമിലി ബോട്ട് യാത്രയിൽ അറിയേണ്ടത്', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ വെജിറ്റേറിയൻ ഫാമിലിയാണ്. ബോട്ട് ഫുഡ് എങ്ങനെ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും ഒരേ മെനു ആയിരിക്കില്ല.'), ('A', 'A', 'അത് മുൻകൂട്ടി ചോദിക്കാമോ?'), ('V', 'wide', 'തീർച്ചയായും, ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കണം.'), ('V', 'V', 'വെജ് ചോയ്സ് ഉറപ്പാക്കാൻ വാട്സാപ്പിൽ മെനു ചോദിക്കുക.'), ('A', 'wide', 'ശരി, ഇത് ഇനിമുതൽ നോക്കാം.')],
 'വെജ് ചോയ്സ്\nമുൻപ് ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബമാണോ? ബോട്ട് യാത്രയ്ക്ക് മുൻപ് ഫുഡ് മെനു ചോദിക്കാൻ മറക്കരുത്.',
 cap_en='Travelling with a vegetarian family? Always check the food menu before booking.',
 cap_mg='Veg family aanoda? Boat trip-nu munpu food menu chodikkan marakkathe.')

duo('fdd316', 'special_diet', 'A', 'veranda', 'അലർജിയുള്ളവർ ബോട്ടിൽ ഫുഡ് കഴിക്കുമ്പോൾ', [('A', 'wide', 'ബാലാ, ഭക്ഷണ അലർജിയുള്ളവർക്ക് ബോട്ടിൽ ഭക്ഷണം എങ്ങനെയD?'), ('V', 'V', 'ശാന്തേ, നിങ്ങളുടെ ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയേണ്ടതുണ്ട്.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ അലർജി വിവരം അറിയിക്കുക.'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഇത് വലിയൊരു ബുദ്ധിമുട്ട് ഒഴിവാക്കും.')],
 'അലർജി വിവരം\nമുൻപ് അറിയിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയുണ്ടോ? ബുക്കിംഗിന് മുൻപ് തന്നെ കാര്യങ്ങൾ വ്യക്തമാക്കുക.',
 cap_en='Have food allergies? Inform them clearly before booking.',
 cap_mg='Food allergy undoda? Booking-nu munpu thanne karyangal vyaktamakku.')
