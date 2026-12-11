# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht060', 'content_creator', 'A', 'canal', '3 കാര്യം: കണ്ടന്റ് ഷൂട്ട്', [('A', 'wide', 'സുനിലേ, വീഡിയോ എടുക്കുമ്പോൾ ഡെക്ക് സുരക്ഷിതമാണോ?'), ('V', 'V', 'പ്രിയേ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്തൊക്കെ വേണം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകളും ഡെക്ക് സുരക്ഷയും നോക്കൂ.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'കൃത്യമായ വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='കണ്ടന്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ ഡെക്കിന്റെ സുരക്ഷയും ലൈഫ് ജാക്കറ്റുകളും ഉറപ്പാക്കണം. ഈ മൂന്ന് കാര്യങ്ങൾ ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Keep safety in mind during content shoots on boats. Always check deck safety and life jackets, and get all details confirmed in writing on WhatsApp.',
 cap_mg='Content shoot cheyyumbol deck safety and life jackets chodhikkuka. Ellam WhatsAppil ezhuthi vanguka.')

duo('sht065', 'brand_shoot', 'A', 'office', 'ഷൂട്ട് പ്ലാൻ മാറിപ്പോയോ?', [('A', 'wide', 'രാഹുലേ, ബ്രാൻഡ് ഷൂട്ടിംഗിൽ അപ്രതീക്ഷിത മാറ്റങ്ങൾ ഉണ്ടായോ?'), ('V', 'V', 'നേഹേ, ഇത് സുഹൃത്തുക്കൾക്കും ബാധകമാണോ?'), ('A', 'A', 'ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.'), ('V', 'wide', 'അവർക്ക് ഈ വിവരം വളരെ ഉപകാരപ്പെടും.')],
 'കൂട്ടുകാർക്ക് ഈ\nറീൽ അയച്ചു കൊടുക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ബ്രാൻഡ് ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. ഷൂട്ട് ചെയ്യുന്നവർക്ക് ഈ വിവരങ്ങൾ തീർച്ചയായും ഉപകാരപ്പെടും.',
 cap_en='Send this reel to your friend who is planning a brand shoot. It will be very useful for their shoot.',
 cap_mg='Brand shoot plan cheyyunna koottukarkku ee reel send cheyyuka. Avarkku ithu valare upakarappedum.')

