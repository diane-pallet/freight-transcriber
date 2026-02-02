"""Canonical freight/logistics glossary with aliases for term detection."""

from __future__ import annotations

# Maps canonical term -> (short definition for matching context, list of aliases/variations)
# Aliases are lowercased for matching. The detector builds regex from these.
FREIGHT_GLOSSARY: dict[str, dict] = {
    "BOL": {
        "aliases": ["bill of lading", "b/l", "bl", "bol"],
        "category": "documentation",
    },
    "AWB": {
        "aliases": ["air waybill", "airway bill", "awb"],
        "category": "documentation",
    },
    "POD": {
        "aliases": ["proof of delivery", "pod"],
        "category": "documentation",
    },
    "COD": {
        "aliases": ["cash on delivery", "collect on delivery", "cod"],
        "category": "payment",
    },
    "FOB": {
        "aliases": ["free on board", "fob"],
        "category": "incoterms",
    },
    "CIF": {
        "aliases": ["cost insurance freight", "cost insurance and freight", "cif"],
        "category": "incoterms",
    },
    "EXW": {
        "aliases": ["ex works", "exw"],
        "category": "incoterms",
    },
    "DDP": {
        "aliases": ["delivered duty paid", "ddp"],
        "category": "incoterms",
    },
    "DAP": {
        "aliases": ["delivered at place", "dap"],
        "category": "incoterms",
    },
    "FTL": {
        "aliases": ["full truckload", "full truck load", "ftl"],
        "category": "shipping_mode",
    },
    "LTL": {
        "aliases": ["less than truckload", "less than truck load", "ltl"],
        "category": "shipping_mode",
    },
    "FCL": {
        "aliases": ["full container load", "fcl"],
        "category": "shipping_mode",
    },
    "LCL": {
        "aliases": ["less than container load", "lcl"],
        "category": "shipping_mode",
    },
    "TEU": {
        "aliases": ["twenty foot equivalent unit", "twenty-foot equivalent unit", "teu"],
        "category": "measurement",
    },
    "FEU": {
        "aliases": ["forty foot equivalent unit", "forty-foot equivalent unit", "feu"],
        "category": "measurement",
    },
    "DRAYAGE": {
        "aliases": ["drayage", "dray"],
        "category": "transport",
    },
    "DEMURRAGE": {
        "aliases": ["demurrage"],
        "category": "fees",
    },
    "DETENTION": {
        "aliases": ["detention"],
        "category": "fees",
    },
    "PER DIEM": {
        "aliases": ["per diem"],
        "category": "fees",
    },
    "DEADHEAD": {
        "aliases": ["deadhead", "dead head", "deadheading"],
        "category": "transport",
    },
    "REEFER": {
        "aliases": ["reefer", "refrigerated container", "refrigerated trailer"],
        "category": "equipment",
    },
    "FLATBED": {
        "aliases": ["flatbed", "flat bed"],
        "category": "equipment",
    },
    "DRY VAN": {
        "aliases": ["dry van", "dryvan"],
        "category": "equipment",
    },
    "CHASSIS": {
        "aliases": ["chassis"],
        "category": "equipment",
    },
    "INTERMODAL": {
        "aliases": ["intermodal", "inter-modal"],
        "category": "transport",
    },
    "TRANSLOAD": {
        "aliases": ["transload", "transloading", "trans-load"],
        "category": "operations",
    },
    "CROSS-DOCK": {
        "aliases": ["cross dock", "cross-dock", "crossdock", "cross docking", "crossdocking"],
        "category": "operations",
    },
    "3PL": {
        "aliases": ["3pl", "third party logistics", "third-party logistics", "3 pl"],
        "category": "services",
    },
    "4PL": {
        "aliases": ["4pl", "fourth party logistics", "fourth-party logistics"],
        "category": "services",
    },
    "FREIGHT BROKER": {
        "aliases": ["freight broker", "freight brokerage"],
        "category": "services",
    },
    "FREIGHT FORWARDER": {
        "aliases": ["freight forwarder", "freight forwarding", "forwarder"],
        "category": "services",
    },
    "CUSTOMS BROKER": {
        "aliases": ["customs broker", "customs brokerage"],
        "category": "services",
    },
    "CBP": {
        "aliases": ["customs and border protection", "cbp", "c.b.p."],
        "category": "regulatory",
    },
    "ISF": {
        "aliases": [
            "importer security filing",
            "isf",
            "10+2",
            "ten plus two",
        ],
        "category": "regulatory",
    },
    "AES": {
        "aliases": ["automated export system", "aes"],
        "category": "regulatory",
    },
    "HTS CODE": {
        "aliases": ["hts code", "harmonized tariff", "hs code", "tariff code", "hts"],
        "category": "regulatory",
    },
    "NMFC": {
        "aliases": ["nmfc", "national motor freight classification"],
        "category": "classification",
    },
    "FREIGHT CLASS": {
        "aliases": ["freight class"],
        "category": "classification",
    },
    "PALLET": {
        "aliases": ["pallet", "palletized", "palletize"],
        "category": "packaging",
    },
    "SKID": {
        "aliases": ["skid"],
        "category": "packaging",
    },
    "LUMPER": {
        "aliases": ["lumper", "lumper fee"],
        "category": "labor",
    },
    "ACCESSORIAL": {
        "aliases": ["accessorial", "accessorials", "accessorial charge"],
        "category": "fees",
    },
    "LIFTGATE": {
        "aliases": ["liftgate", "lift gate", "tailgate"],
        "category": "equipment",
    },
    "BOBTAIL": {
        "aliases": ["bobtail", "bob tail", "bobtailing"],
        "category": "transport",
    },
    "DROP TRAILER": {
        "aliases": ["drop trailer", "trailer drop", "drop and hook"],
        "category": "operations",
    },
    "LIVE LOAD": {
        "aliases": ["live load", "live unload", "live loading"],
        "category": "operations",
    },
    "WAREHOUSE": {
        "aliases": ["warehouse", "warehousing"],
        "category": "facilities",
    },
    "DISTRIBUTION CENTER": {
        "aliases": ["distribution center", "dc", "distribution centre"],
        "category": "facilities",
    },
    "LAST MILE": {
        "aliases": ["last mile", "last-mile", "final mile"],
        "category": "transport",
    },
    "LINE HAUL": {
        "aliases": ["line haul", "linehaul", "line-haul"],
        "category": "transport",
    },
    "MANIFEST": {
        "aliases": ["manifest", "cargo manifest", "freight manifest"],
        "category": "documentation",
    },
    "CONSIGNEE": {
        "aliases": ["consignee"],
        "category": "parties",
    },
    "CONSIGNOR": {
        "aliases": ["consignor", "shipper"],
        "category": "parties",
    },
    "CARRIER": {
        "aliases": ["carrier", "common carrier", "contract carrier"],
        "category": "parties",
    },
    "ETA": {
        "aliases": ["eta", "estimated time of arrival"],
        "category": "tracking",
    },
    "ETD": {
        "aliases": ["etd", "estimated time of departure"],
        "category": "tracking",
    },
    "ASN": {
        "aliases": ["asn", "advance ship notice", "advanced shipping notice"],
        "category": "documentation",
    },
    "EDI": {
        "aliases": ["edi", "electronic data interchange"],
        "category": "technology",
    },
    "TMS": {
        "aliases": ["tms", "transportation management system"],
        "category": "technology",
    },
    "WMS": {
        "aliases": ["wms", "warehouse management system"],
        "category": "technology",
    },
    "BILL OF MATERIALS": {
        "aliases": ["bill of materials", "bom"],
        "category": "documentation",
    },
    "OCEAN FREIGHT": {
        "aliases": ["ocean freight", "sea freight", "ocean shipping"],
        "category": "shipping_mode",
    },
    "AIR FREIGHT": {
        "aliases": ["air freight", "air cargo", "air shipping"],
        "category": "shipping_mode",
    },
    "BONDED WAREHOUSE": {
        "aliases": ["bonded warehouse", "bonded storage"],
        "category": "facilities",
    },
    "FREE TRADE ZONE": {
        "aliases": ["free trade zone", "ftz", "foreign trade zone"],
        "category": "regulatory",
    },
    "CONTAINER YARD": {
        "aliases": ["container yard", "cy"],
        "category": "facilities",
    },
    "PORT OF ENTRY": {
        "aliases": ["port of entry", "poe"],
        "category": "regulatory",
    },
    "BILL OF EXCHANGE": {
        "aliases": ["bill of exchange"],
        "category": "payment",
    },
    "LETTER OF CREDIT": {
        "aliases": ["letter of credit", "l/c", "lc"],
        "category": "payment",
    },
    "INCOTERMS": {
        "aliases": ["incoterms", "incoterm"],
        "category": "incoterms",
    },
    "DUNNAGE": {
        "aliases": ["dunnage"],
        "category": "packaging",
    },
    "TARE WEIGHT": {
        "aliases": ["tare weight", "tare"],
        "category": "measurement",
    },
    "GROSS WEIGHT": {
        "aliases": ["gross weight"],
        "category": "measurement",
    },
    "PAYLOAD": {
        "aliases": ["payload"],
        "category": "measurement",
    },
    "CWT": {
        "aliases": ["cwt", "hundredweight"],
        "category": "measurement",
    },
    "SPOT RATE": {
        "aliases": ["spot rate", "spot quote", "spot market"],
        "category": "pricing",
    },
    "CONTRACT RATE": {
        "aliases": ["contract rate", "committed rate"],
        "category": "pricing",
    },
    "FUEL SURCHARGE": {
        "aliases": ["fuel surcharge", "fsc"],
        "category": "fees",
    },
    "DEADFREIGHT": {
        "aliases": ["dead freight", "deadfreight"],
        "category": "fees",
    },
    "SEAL NUMBER": {
        "aliases": ["seal number", "container seal"],
        "category": "tracking",
    },
    "PRO NUMBER": {
        "aliases": ["pro number", "pro #", "progressive number"],
        "category": "tracking",
    },
    "PICKUP NUMBER": {
        "aliases": ["pickup number", "pu number", "pick up number"],
        "category": "tracking",
    },
    "APPOINTMENT": {
        "aliases": ["delivery appointment", "pickup appointment"],
        "category": "operations",
    },
    "DOCK": {
        "aliases": ["loading dock", "dock door"],
        "category": "facilities",
    },
    "YARD JOCKEY": {
        "aliases": ["yard jockey", "hostler", "spotter"],
        "category": "labor",
    },
    "OWNER OPERATOR": {
        "aliases": ["owner operator", "owner-operator", "o/o"],
        "category": "parties",
    },
    "BROKER AUTHORITY": {
        "aliases": ["broker authority", "mc number", "mc authority"],
        "category": "regulatory",
    },
    "DOT NUMBER": {
        "aliases": ["dot number", "usdot", "dot #"],
        "category": "regulatory",
    },
    "FMCSA": {
        "aliases": ["fmcsa", "federal motor carrier safety administration"],
        "category": "regulatory",
    },
    "HAZMAT": {
        "aliases": ["hazmat", "hazardous materials", "dangerous goods", "dg"],
        "category": "classification",
    },
    "OVERWEIGHT": {
        "aliases": ["overweight", "over weight"],
        "category": "compliance",
    },
    "OVERSIZE": {
        "aliases": ["oversize", "oversized", "over dimension", "overdimensional"],
        "category": "compliance",
    },
    "WEIGH STATION": {
        "aliases": ["weigh station", "scale house"],
        "category": "compliance",
    },
    "HOURS OF SERVICE": {
        "aliases": ["hours of service", "hos"],
        "category": "compliance",
    },
    "ELD": {
        "aliases": ["eld", "electronic logging device"],
        "category": "compliance",
    },
    "RATE CONFIRMATION": {
        "aliases": ["rate confirmation", "rate con", "ratecon"],
        "category": "documentation",
    },
    "TENDER": {
        "aliases": ["freight tender", "load tender"],
        "category": "operations",
    },
}

# Ambiguous terms that should only match when other freight terms are nearby
AMBIGUOUS_TERMS = {"CARRIER", "DOCK", "CHASSIS", "PALLET", "WAREHOUSE", "SKID", "PAYLOAD", "TARE WEIGHT"}
