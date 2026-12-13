# family: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd143', 'kids_small', 'B', 'houseboat', 'Kuttikalumayi houseboat safe aano?', [('A', 'wide', 'ബൈജൂ, കുട്ടികളോടൊപ്പം ബോട്ട് യാത്ര സുരക്ഷിതമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അതെ, പക്ഷെ എന്ത് ശ്രദ്ധിക്കണം?'), ('A', 'A', 'എല്ലാവർക്കും, കുട്ടി സൈസ് ഉൾപ്പെടെ, ലൈഫ് ജാക്കറ്റ് വേണം.'), ('V', 'wide', 'ലൈഫ് ജാക്കറ്റ് ഉറപ്പാണെങ്കിൽ, യാത്ര സന്തോഷം.')],
 'ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കൂ\nസുരക്ഷയാണ് മുഖ്യം', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളോടെ ഹൗസ്\u200cബോട്ട് യാത്രയിൽ ലൈഫ് ജാക്കറ്റ് അവശ്യമാണ്. എല്ലാവർക്കും, കുട്ടിയുടെ വലുപ്പം കൂടി, വേണം. ഇതു സഹായകമോ?',
 cap_en='Life jackets are essential for houseboat trips with kids. Everyone, including child sizes, must wear them. Is this helpful?',
 cap_mg='Kuttikalodoppam houseboat trip il life jacket avashyam. Ellavarkkum, kid size um venam. Ith help aayi?')

duo('fmd145', 'joint_family', 'B', 'kitchen', 'Kuttikalkku spicy food aano?', [('A', 'wide', 'രാജേഷേ, കുട്ടികൾക്ക് ഹൗസ്\u200cബോട്ട് ഭക്ഷണം കട്ടിയാണോ?'), ('V', 'V', 'ബിന്ദൂ, അത് അവർക്കു ബുദ്ധിമുട്ട് സൃഷ്ടിക്കാം.'), ('A', 'A', 'മൈൽഡ് മസാലയും സോഫ്റ്റ് ഫ്ലേവറും മുൻകൂട്ടി ചോദിക്കുക, വാട്\u200cസ്ആപ്പിൽ രേഖപ്പെടുത്തൂ.'), ('V', 'wide', 'മൈൽഡ് ഫുഡ്, കുട്ടികൾക്ക് സന്തോഷം.')],
 'മൈൽഡ് ഭക്ഷണം ഉറപ്പാക്കൂ\nകുട്ടികൾക്ക് സന്തോഷം', topics.CTAS['family'][0], theme='new',
 cap_ml='കുട്ടികൾക്ക് മൈൽഡ് ഭക്ഷണം ആവശ്യമാണ്. മസാല കുറവായി, സോഫ്റ്റ് ഫ്ലേവർ ചോദിച്ച്, വാട്\u200cസ്ആപ്പിൽ ഉറപ്പാക്കൂ. ഇത് നിങ്ങളെ സഹായിച്ചോ?',
 cap_en='Kids need mild food. Request less spice and soft flavor, confirm via WhatsApp. Did this help you?',
 cap_mg='Kids need mild food. Less spice, soft flavor request, WhatsApp le confirm cheyyuka. Help aayi?')
