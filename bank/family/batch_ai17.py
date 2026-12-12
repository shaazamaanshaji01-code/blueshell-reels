# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd077', 'joint_family', 'B', 'jetty', 'വലിയ കുടുംബം ഒരേ ബോട്ടിൽ\nയാത്ര ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'അജ്മലേ, എല്ലാവർക്കും ഒരേ ബോട്ടിൽ സൗകര്യമോ?'), ('V', 'V', 'ഫാത്തിമാ, അംഗങ്ങളുടെ എണ്ണം നോക്കണം.'), ('A', 'A', 'റൂമുകളുടെ വിവരങ്ങൾ ചോദിച്ചറിയൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ ലിസ്റ്റ് വാങ്ങി സൂക്ഷിക്കൂ.')],
 'വലിയ കുടുംബ യാത്ര\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['family'][0], theme='crm',
 cap_ml='വലിയ കുടുംബവുമായി ഒരേ ബോട്ടിൽ യാത്ര ചെയ്യുമ്പോൾ അംഗങ്ങളുടെ എണ്ണവും റൂമുകളുടെ സൗകര്യവും മുൻകൂട്ടി ചോദിക്കണം. ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്ന്.',
 cap_en='Travelling with a large family in one boat needs proper planning. Check room limits and guest capacity on WhatsApp.',
 cap_mg='Valiya kudumbamayi oru boatil yatra cheyyumbol angangalude ennavum roomukalude soukaryavum chodikkuka. Ithupole WhatsAppil ezhuthi vanguka.')

duo('fmd079', 'non_swimmers', 'A', 'sunset', 'നീന്തൽ അറിയാത്തവർ\nഡെക്കിൽ ഇരിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട രഹസ്യം!', [('A', 'wide', 'ലിജോ, ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണോ?'), ('V', 'V', 'രശ്മീ, എല്ലാവർക്കും അത് കിട്ടുമോ?'), ('A', 'A', 'ഓപ്പൺ ഡെക്കിൽ ജാക്കറ്റ് ഇടുക.'), ('V', 'wide', 'സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക.')],
 'സുരക്ഷയാണ് പ്രധാനം\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ ഓപ്പൺ ഡെക്കിൽ ഇരിക്കുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് സുരക്ഷിതമാണ്. ഇത്തരം കാര്യങ്ങൾ യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Non-swimmers must wear life jackets on open decks. Always clarify safety measures before the trip.',
 cap_mg='Neenthal ariyathavar open deckil irikkumbol life jacket dharikkunnathu surakshithamanu. Ithupole karyangal yatrakkum munpu chodichu manassilakkuka.')

duo('fmd080', 'first_family_trip', 'B', 'hotellobby', 'കുടുംബത്തോടൊപ്പം\nആദ്യ യാത്ര പോകുന്നവർക്ക്\nഈ വീഡിയോ അയക്കൂ!', [('A', 'wide', 'ജെയ്സൺ, ആദ്യ യാത്രയിൽ എന്ത് തെറ്റും?'), ('V', 'V', 'നീതൂ, വിവരങ്ങൾ ചോദിക്കാതെ പോകുന്നത്.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങുക.'), ('V', 'wide', 'സുരക്ഷിതമായി യാത്ര ആസ്വദിക്കൂ.')],
 'കുടുംബ യാത്രയ്ക്ക്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. എല്ലാ വിവരങ്ങളും മുൻകൂട്ടി ചോദിച്ചറിയാൻ പറയൂ.',
 cap_en='Send this video to a friend planning their first family boat trip. Remind them to check all details beforehand.',
 cap_mg='Aadyamaayi kudumbathoppam boat yatra plan cheyyunna kootukarku ee video ayachu kodukku. Ella വിവരങ്ങളും munkootti chodichariyuka.')

