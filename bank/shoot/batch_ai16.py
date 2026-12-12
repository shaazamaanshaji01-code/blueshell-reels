# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd083', 'content_creator', 'B', 'canal', 'ബോட்டில் ഷൂട്ട് ചെയ്യാൻ\nപെർമിഷൻ ചോദിച്ചോ?', [('A', 'wide', 'സുനിലേ, വീഡിയോ ഷൂട്ട് ചെയ്യാൻ അനുമതി വേണോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാ ബോട്ടിനും ഒരേ നിയമമാണോ?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'അനുമതിയും റൂട്ടും എഴുതി വാങ്ങി വയ്ക്കുക.')],
 'പെർമിഷൻ ചോദിക്കൂ\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കണ്ടന്റ് ക്രിയേറ്റർമാർ ബോട്ട് യാത്രകളിൽ വീഡിയോ എടുക്കുമ്പോൾ അനുമതിയെക്കുറിച്ച് ചോദിക്കേണ്ടതുണ്ട്. ഓരോ ബോട്ടിനും അവരുടേതായ നിബന്ധനകൾ ഉണ്ടായിരിക്കാം. വാട്സാപ്പ് വഴി ഇവ എഴുതി വാങ്ങി സൂക്ഷിക്കുന്നത് നന്നായിരിക്കും.',
 cap_en='Content creators should always check for shooting permissions before filming on board. Rules and permissions vary by boat and operator. It is always wise to get these details confirmed in writing via WhatsApp.',
 cap_mg='Content creators boat-il video edukkumbol permission chodikkendathu undu. Oro boat-um rules vyathyasappedaam. WhatsApp vazhi ithu ezhuthi vaangikkuka.')

