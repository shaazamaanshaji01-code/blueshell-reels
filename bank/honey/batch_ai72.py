# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd345', 'surprise_planner', 'B', 'balcony', 'ഹണിമൂൺ യാത്രയ്ക്ക് ഈ ബോട്ട് അയക്കൂ', [('A', 'wide', 'വിവേക്, എന്റെ കൂട്ടുകാരൻ ഹണിമൂണിന് പോകുന്നുണ്ട്.'), ('V', 'V', 'അമ്മൂ, അവന് ഈ കായൽ യാത്രയെ കുറിച്ച് അറിയാമോ?'), ('A', 'A', 'ഇല്ല, അവന് എന്ത് വിവരണമാണ് കൊടുക്കേണ്ടത്?'), ('V', 'wide', 'ഈ വീഡിയോ അവന് അയച്ചു കൊടുക്കൂ.'), ('V', 'V', 'ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ചോദിക്കേണ്ട കാര്യങ്ങൾ അറിയാം.'), ('A', 'wide', 'ഞാൻ ഇത് അവന് ഇപ്പോൾ തന്നെ അയച്ചു കൊടുക്കാം.')],
 'ഹണിമൂണിന് പോകുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is planning a honeymoon trip.',
 cap_mg='Honeymoon trip plan cheyyunna koottukaaranu ee video anchu kodukku.')

