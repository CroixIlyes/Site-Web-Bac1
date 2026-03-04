def get_airplane_classes():
    return {
       "S": "Small",
       "M": "Medium",
       "H": "Heavy",
       "J": "Jumbo"
   }
    
def get_airplanes():    
    return [
        {
            "iata_aircraft": "100",
            "name": "Fokker 100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "141",
            "name": "BAe 146-100 Pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "142",
            "name": "BAe 146-200 Pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "143",
            "name": "BAe 146-300 Pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "146",
            "name": "BAe 146 all pax models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "14F",
            "name": "BAe 146 Freighter (-100/200/300QT & QC)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "14X",
            "name": "BAe 146 Freighter (-100QT & QC)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "14Y",
            "name": "BAe 146 Freighter (-200QT & QC)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "14Z",
            "name": "BAe 146 Freighter (-200QT & QC)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "290",
            "name": "Embraer E190-E2",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "295",
            "name": "Embraer E195-E2",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "221",
            "name": "Airbus A220-100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "223",
            "name": "Airbus A220-200",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "310",
            "name": "Airbus A310 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "312",
            "name": "Airbus A310-200 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "313",
            "name": "Airbus A310-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "318",
            "name": "Airbus A318",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "319",
            "name": "Airbus A319 Ceo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "31F",
            "name": "Airbus A310 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "31N",
            "name": "Airbus A319 Neo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "31X",
            "name": "Airbus A310-200 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "31Y",
            "name": "Airbus A310-300 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "320",
            "name": "Airbus A320-100/200 Ceo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "321",
            "name": "Airbus A321-100/200 Ceo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32A",
            "name": "Airbus A320-200 Ceo (Sharklets)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32C",
            "name": "Airbus A318 (Sharkelts)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32D",
            "name": "Airbus A319 Ceo (Sharklets)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32N",
            "name": "Airbus A320-200 Neo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32Q",
            "name": "Airbus A321-200 Neo",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "32S",
            "name": "Airbus A318/319/320/321",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "330",
            "name": "Airbus A330 all models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "332",
            "name": "Airbus A330-200",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "333",
            "name": "Airbus A330-300",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": None,
            "name": "Airbus A330-700 Beluga XL",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "338",
            "name": "Airbus A330-800 Neo",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "339",
            "name": "Airbus A330-900 Neo",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "33X",
            "name": "Airbus A330-200 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "340",
            "name": "Airbus A340 all models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "342",
            "name": "Airbus A340-200",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "343",
            "name": "Airbus A340-300",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "345",
            "name": "Airbus A340-500",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "346",
            "name": "Airbus A340-600",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "351",
            "name": "Airbus A350-1000",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "359",
            "name": "Airbus A350-900",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "380",
            "name": "Airbus A380 pax",
            "aircraft_type": "J"
        },
        {
            "iata_aircraft": "38F",
            "name": "Airbus A380 Freighter",
            "aircraft_type": "J"
        },
        {
            "iata_aircraft": "703",
            "name": "Boeing 707-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "707",
            "name": "Boeing 707/720 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "70F",
            "name": "Boeing 707 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "70M",
            "name": "Boeing 707 Combi",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "717",
            "name": "Boeing 717",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "721",
            "name": "Boeing 727-100 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "722",
            "name": "Boeing 727-200 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "727",
            "name": "Boeing 727 all pax models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72B",
            "name": "Boeing 727-100 Mixed Configuration",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72C",
            "name": "Boeing 727-200 Mixed Configuration",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72F",
            "name": "Boeing 727 Freighter (-100/200)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72M",
            "name": "Boeing 727 Combi",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72S",
            "name": "Boeing 727-200 Advanced pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72W",
            "name": "Boeing 727-200 (winglets) pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72X",
            "name": "Boeing 727-100 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "72Y",
            "name": "Boeing 727-200 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "731",
            "name": "Boeing 737-100 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "732",
            "name": "Boeing 737-200 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "733",
            "name": "Boeing 737-300 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "734",
            "name": "Boeing 737-400 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "735",
            "name": "Boeing 737-500 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "736",
            "name": "Boeing 737-600 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "737",
            "name": "Boeing 737 all pax models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "738",
            "name": "Boeing 737-800 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "739",
            "name": "Boeing 737-900 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73C",
            "name": "Boeing 737-300 (winglets) pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73E",
            "name": "Boeing 737-500 (winglets)pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73F",
            "name": "Boeing 737 all Freighter models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73G",
            "name": "Boeing 737-700 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73H",
            "name": "Boeing 737-800 (winglets) pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73J",
            "name": "Boeing 737-900 (winglets) pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73L",
            "name": "Boeing 737-200 Combi",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73M",
            "name": "Boeing 737 Combi",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73P",
            "name": "Boeing 737-400 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73Q",
            "name": "Boeing 737-400 Combi",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73R",
            "name": "Boeing 737-700 Combi",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73W",
            "name": "Boeing 737-700 (winglets) pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73X",
            "name": "Boeing 737-200 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "73Y",
            "name": "Boeing 737-300 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "741",
            "name": "Boeing 747-100 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "742",
            "name": "Boeing 747-200 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "743",
            "name": "Boeing 747-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "744",
            "name": "Boeing 747-400 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "747",
            "name": "Boeing 747 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "748",
            "name": "Boeing 747-8 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74B",
            "name": "Boeing 747-400 Swingtail Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74C",
            "name": "Boeing 747-200 Combi",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74D",
            "name": "Boeing 747-300 Combi",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74E",
            "name": "Boeing 747-400 Combi",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74F",
            "name": "Boeing 747 all Freighter models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74H",
            "name": "Boeing 747-8I Passenger",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74J",
            "name": "Boeing 747-400 (Domestic) pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74L",
            "name": "Boeing 747SP",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74M",
            "name": "Boeing 747 all Combi models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74N",
            "name": "Boeing 747-8F",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74R",
            "name": "Boeing 747SR pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74T",
            "name": "Boeing 747-100 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74U",
            "name": "Boeing 747-300 / 747-200 SUD    Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74V",
            "name": "Boeing 747SR Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74X",
            "name": "Boeing 747-200 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "74Y",
            "name": "Boeing 747-400 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "752",
            "name": "Boeing 757-200 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "753",
            "name": "Boeing 757-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "757",
            "name": "Boeing 757 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "75F",
            "name": "Boeing 757 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "75M",
            "name": "Boeing 757 Mixed Configuration",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "75T",
            "name": "Boeing 757-300 (winglets) pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "75W",
            "name": "Boeing 757-200 (winglets) pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "762",
            "name": "Boeing 767-200 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "763",
            "name": "Boeing 767-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "764",
            "name": "Boeing 767-400 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "767",
            "name": "Boeing 767 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "76F",
            "name": "Boeing 767 all Freighter models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "76W",
            "name": "Boeing 767-300 (winglets) pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "76V",
            "name": "Boeing 767-300 (winglets) Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "76X",
            "name": "Boeing 767-200 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "76Y",
            "name": "Boeing 767-300 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "772",
            "name": "Boeing 777-200 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "773",
            "name": "Boeing 777-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "777",
            "name": "Boeing 777 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "77F",
            "name": "Boeing 777 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "77L",
            "name": "Boeing 777-200LR pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "77W",
            "name": "Boeing 777-300ER pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "77X",
            "name": "Boeing 777-200 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "781",
            "name": "Boeing 787-10 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "788",
            "name": "Boeing 787-8 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "789",
            "name": "Boeing 787-9 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "7M7",
            "name": "Boeing 737 MAX 7 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "7M8",
            "name": "Boeing 737 MAX 8 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "7M9",
            "name": "Boeing 737 MAX 9 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "7MJ",
            "name": "Boeing 737 MAX 10 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "A22",
            "name": "Antonov AN-22",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A26",
            "name": "Antonov AN-26",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A28",
            "name": "Antonov AN-28 / PZL Miele M-28 Skytruck",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A30",
            "name": "Antonov AN-30",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A32",
            "name": "Antonov AN-32",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A38",
            "name": "Antonov AN-38",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "A40",
            "name": "Antonov AN-140",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "A4F",
            "name": "Antonov AN-124 Ruslan",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "A5F",
            "name": "Antonov AN-225",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "A81",
            "name": "Antonov AN-148-100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AB3",
            "name": "Airbus Industrie A300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "AB4",
            "name": "Airbus Industrie A300B2/B4/C4 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "AB6",
            "name": "Airbus Industrie A300-600 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ABB",
            "name": "Airbus Industrie A300-600ST Beluga Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ABF",
            "name": "Airbus Industrie A300 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ABX",
            "name": "Airbus Industrie A300C4/F4 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ABY",
            "name": "Airbus Industrie A600-600 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ACD",
            "name": "Gulfstream/Rockwell (Aero) Commander/Turbo Commander",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "ACP",
            "name": "Gulfstream/Rockwell (Aero) Commander",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "ACT",
            "name": "Gulfstream/Rockwell (Aero) Turbo Commander",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "AGH",
            "name": "Agusta A109",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "ALM",
            "name": "Ayres LM-200 Loadmaster",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AN4",
            "name": "Antonov AN-24",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AN6",
            "name": "Antonov AN-26 / AN-30 /AN-32",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AN7",
            "name": "Antonov AN-72 / AN-74",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ANF",
            "name": "Antonov AN-12",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "APH",
            "name": "Eurocopter (Aerospatiale) SA330 Puma / AS332 Super Puma",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "AR1",
            "name": "Avro RJ100 Avroliner",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AR7",
            "name": "Avro RJ70 Avroliner",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AR8",
            "name": "Avro RJ85 Avroliner",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ARJ",
            "name": "Avro RJ70 / RJ85 / RJ100 Avroliner",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ARX",
            "name": "Avro RJX85 / RJX100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AT4",
            "name": "Aerospatiale/Alenia ATR 42-300 / 320",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AT5",
            "name": "Aerospatiale/Alenia ATR 42-500",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AT7",
            "name": "Aerospatiale/Alenia ATR 72",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ATD",
            "name": "Aerospatiale/Alenia ATR 42-400",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ATF",
            "name": "Aerospatiale/Alenia ATR 72 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ATP",
            "name": "British Aerospace ATP",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ATR",
            "name": "Aerospatiale/Alenia ATR 42/ ATR 72",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AX1",
            "name": "Avro RJX100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "AX8",
            "name": "Avro RJX85",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B11",
            "name": "British Aerospace (BAC) One Eleven / RomBAC One Eleven",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B12",
            "name": "British Aerospace (BAC) One Eleven 200",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B13",
            "name": "British Aerospace (BAC) One Eleven 300",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B14",
            "name": "British Aerospace (BAC) One Eleven 400/475",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B15",
            "name": "British Aerospace (BAC) One Eleven 500 / RomBAC One Eleven",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "B72",
            "name": "Boeing 720B pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "BE1",
            "name": "Beechcraft 1900/1900C/1900D",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "BE2",
            "name": "Beechcraft twin piston engines",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BEC",
            "name": "Beechcraft light aircraft",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BEH",
            "name": "Beechcraft 1900D",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "BEP",
            "name": "Beechcraft light aircraft - single engine",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BES",
            "name": "Beechcfrat 1900/1900C",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "BET",
            "name": "Beechcraft light aircraft - twin turboprop engine",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BH2",
            "name": "Bell Helicopters",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "BNI",
            "name": "Pilatus Britten-Norman BN-2A/B Islander",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BNT",
            "name": "Pilatus Britten-Norman BN-2A Mk III Trislander",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "BUS",
            "name": "Bus",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "C27",
            "name": "COMAC ARJ21",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": None,
            "name": "COMAC C919",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CCJ",
            "name": "Canadair Challenger",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CCX",
            "name": "Canadair Global Express",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CD2",
            "name": "Government Aircraft Factories N22B / N24A Nomad",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CL4",
            "name": "Canadair CL-44",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CN1",
            "name": "Cessna light aircraft - single piston engine",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CN2",
            "name": "Cessna light aircraft - twin piston engines",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CN7",
            "name": "Cessna 750 Citation X",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CNA",
            "name": "Cessna light aircraft",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CNC",
            "name": "Cessna light aircraft - single turboprop engine",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CNJ",
            "name": "Cessna Citation",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CNT",
            "name": "Cessna light aircraft - twin turboprop engines",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "CR1",
            "name": "Canadair Regional Jet 100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CR2",
            "name": "Canadair Regional Jet 200",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CR7",
            "name": "Canadair Regional Jet 700",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CR9",
            "name": "Canadair Regional Jet 900",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CRA",
            "name": "Canadair Regional Jet 705",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CRF",
            "name": "Canadair Regional Jet Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CRJ",
            "name": "Canadair Regional Jet",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CRK",
            "name": "Canadair Regional Jet 1000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CRV",
            "name": "Aerospatiale (Sud Aviation) Se.210 Caravelle",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CS1",
            "name": "Bombardier C Series CS100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CS2",
            "name": "CASA / IPTN 212 Aviocar",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CS3",
            "name": "Bombardier C Series CS300",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CS5",
            "name": "CASA / IPTN CN-235",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CV2",
            "name": "Convair CV-240 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CV4",
            "name": "Convair CV-440 Metropolitan pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CV5",
            "name": "Convair CV-580 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CVF",
            "name": "Convair CV-240 / 440 / 580 / 600 / 640 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CVR",
            "name": "Convair CV-240 / 440 / 580 / 600 / 640 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CVV",
            "name": "Convair CV-240 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CVX",
            "name": "Convair CV-440 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CVY",
            "name": "Convair CV-580 / 600 / 640 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "CWC",
            "name": "Curtiss C-46 Commando",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D10",
            "name": "Douglas DC-10 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D11",
            "name": "Douglas DC-10-10/15 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D1C",
            "name": "Douglas DC-10-30/40 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D1F",
            "name": "Douglas DC-10 all Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D1M",
            "name": "Douglas DC-10 all Combi models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D1X",
            "name": "Douglas DC-10-10 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D1Y",
            "name": "Douglas DC-10-30 / 40 Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D28",
            "name": "Fairchild Dornier Do.228",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "D38",
            "name": "Fairchild Dornier Do.328",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D3F",
            "name": "Douglas DC-3 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D6F",
            "name": "Douglas DC-6A/B/C Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D8F",
            "name": "Douglas DC-8 all Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8L",
            "name": "Douglas DC-8-62 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8M",
            "name": "Douglas DC-8 all Combi models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8Q",
            "name": "Douglas DC-8-72 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8T",
            "name": "Douglas DC-8-50 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8X",
            "name": "Douglas DC-8-61 / 62 / 63 Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D8Y",
            "name": "Douglas DC-8-71 / 72 / 73 Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "D91",
            "name": "Douglas DC-9-10 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D92",
            "name": "Douglas DC-9-20 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D93",
            "name": "Douglas DC-9-30 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D94",
            "name": "Douglas DC-9-40 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D95",
            "name": "Douglas DC-9-50 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D9C",
            "name": "Douglas DC-9-30 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D9D",
            "name": "Douglas DC-9-40 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D9F",
            "name": "Douglas DC-9 all Freighters",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "D9X",
            "name": "Douglas DC-9-10 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DC3",
            "name": "Douglas DC-3 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DC4",
            "name": "Douglas DC-4 pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DC6",
            "name": "Douglas DC6A/B pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DC8",
            "name": "Douglas DC-8 all pax models",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "DC9",
            "name": "Douglas DC-9 all pax models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DF2",
            "name": "Dassault (Breguet Mystere) Falcon 10 / 100 / 20 / 200 / 2000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DF3",
            "name": "Dassault (Breguet Mystere) Falcon 50 / 900",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DFL",
            "name": "Dassault (Breguet Mystere) Falcon",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH1",
            "name": "De Havilland Canada DHC-8-100 Dash 8 / 8Q",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH2",
            "name": "De Havilland Canada DHC-8-200 Dash 8 / 8Q",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH3",
            "name": "De Havilland Canada DHC-8-300 Dash 8 / 8Q",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH4",
            "name": "De Havilland Canada DHC-8-400 Dash 8Q",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH7",
            "name": "De Havilland Canada DHC-7 Dash 7",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DH8",
            "name": "De Havilland Canada DHC-8 Dash 8 all models",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DHB",
            "name": "De Havilland Canada DHC-2 Beaver / Turbo Beaver",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHC",
            "name": "De Havilland Canada DHC-4 Caribou",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "DHD",
            "name": "De Havilland DH.104 Dove",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHH",
            "name": "De Havilland DH.114 Heron",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHL",
            "name": "De Havilland Canada DHC-3 Turbo Otter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHO",
            "name": "De Havilland Canada DHC-3 Otter / Turbo Otter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHP",
            "name": "De Havilland Canada DHC-2 Beaver",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHR",
            "name": "De Havilland Canada DHC-2 Turbo-Beaver",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHS",
            "name": "De Havilland Canada DHC-3 Otter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "DHT",
            "name": "De Havilland Canada DHC-6 Twin Otter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "E70",
            "name": "Embraer 170",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "E90",
            "name": "Embraer 190",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "EC3",
            "name": "Eurocopter EC.130",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "E75",
            "name": "Embraer 175 (Short wing)",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "E95",
            "name": "Embraer 195",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "EM2",
            "name": "Embraer EMB.120 Brasilia",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "EMB",
            "name": "Embraer EMB.110 Bandeirnate",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "EMJ",
            "name": "Embraer 170/190",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ER3",
            "name": "Embraer RJ135",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ER4",
            "name": "Embraer RJ145 Amazon",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ERD",
            "name": "Embraer RJ140",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "ERJ",
            "name": "Embraer RJ135 / RJ140 / RJ145",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F21",
            "name": "Fokker F.28 Fellowship 1000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F22",
            "name": "Fokker F.28 Fellowship 2000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F23",
            "name": "Fokker F.28 Fellowship 3000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F24",
            "name": "Fokker F.28 Fellowship 4000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F27",
            "name": "Fokker F.27 Friendship / Fairchild F.27",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F28",
            "name": "Fokker F.28 Fellowship",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F50",
            "name": "Fokker 50",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F5F",
            "name": "Fokker 50 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "F70",
            "name": "Fokker 70",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "FA7",
            "name": "Fairchild Dornier 728JET",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "FK7",
            "name": "Fairchild FH.227",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "FRJ",
            "name": "Fairchild Dornier 328JET",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "GRG",
            "name": "Grumman G.21 Goose",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "GRJ",
            "name": "Gulfstream Aerospace G-1159 Gulfstream  II / III / IV / V",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "GRM",
            "name": "Grumman G.73 Turbo Mallard",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "GRS",
            "name": "Gulfstream Aerospace G-159 Gulfstream I",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "H25",
            "name": "British Aerospace (Hawker Siddeley) HS.125",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "HEC",
            "name": "Helio H-250 Courier / H-295 / 385 Super Courier",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "HOV",
            "name": "Hovercraft",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "HS7",
            "name": "Hawker Siddeley HS.748",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "I14",
            "name": "Ilyushin IL114",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "I93",
            "name": "Ilyushin IL96-300 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "I9F",
            "name": "Ilyushin IL96 Freighters",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "I9M",
            "name": "Ilyushin IL96M pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "I9X",
            "name": "Ilyushin IL96-300 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "I9Y",
            "name": "Ilyushin IL96T Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "IL6",
            "name": "Ilyushin IL62",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "IL7",
            "name": "Ilyushin IL76",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "IL8",
            "name": "Ilyushin IL18",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "IL9",
            "name": "Ilyushin IL96 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "ILW",
            "name": "Ilyushin IL86",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "J31",
            "name": "British Aerospace Jetstream 31",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "J32",
            "name": "British Aerospace Jetstream 32",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "J41",
            "name": "British Aerospace Jetstream 41",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "JST",
            "name": "British Aerospace Jetstream 31 / 32 / 41",
            "aircraft_type": "L/M"
        },
        {
            "iata_aircraft": "JU5",
            "name": "Junkers Ju52/3M",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "L10",
            "name": "Lockheed L-1011 Tristar pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "L11",
            "name": "Lockheed L-1011 1 / 50 / 100 / 150 / 200 / 250 Tristar pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "L15",
            "name": "Lockheed L-1011 500 Tristar pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "L1F",
            "name": "Lockheed L-1011 Tristar Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "L49",
            "name": "Lockheed L-1049 Super Constellation",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "L4T",
            "name": "LET 410",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "LCH",
            "name": "Launch - Boat",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "LMO",
            "name": "Limousine",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "LOE",
            "name": "Lockheed L-188 Electra pax",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "LOF",
            "name": "Lockheed L-188 Electra Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "LOH",
            "name": "Lockheed L-182 / 282 / 382 (L-100) Hercules",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "LOM",
            "name": "Lockheed L-188 Electra Mixed Configuration",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "LRJ",
            "name": "Gates Learjet",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M11",
            "name": "McDonnell Douglas MD11 pax",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "M1F",
            "name": "McDonnell Douglas MD11 Freighter",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "M1M",
            "name": "McDonnell Douglas MD11 Mixed Configuration",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "M80",
            "name": "McDonnell Douglas MD80",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M81",
            "name": "McDonnell Douglas MD81",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M82",
            "name": "McDonnell Douglas MD82",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M83",
            "name": "McDonnell Douglas MD83",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M87",
            "name": "McDonnell Douglas MD87",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M88",
            "name": "McDonnell Douglas MD88",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "M90",
            "name": "McDonnell Douglas MD90",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "MBH",
            "name": "Eurocopter (MBB) Bo.105",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "MD9",
            "name": "MD Helicopters MD900 Explorer",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "MIH",
            "name": "MIL Mi-8 / Mi-17 / Mi-171 / Mil-172",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "MU2",
            "name": "Mitsubishi Mu-2",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "ND2",
            "name": "Aerospatiale (Nord) 262",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "NDC",
            "name": "Aerospatiale SN.601 Corvette",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "NDE",
            "name": "Eurocopter (Aerospatiale) AS350 Ecureuil / AS355 Ecureuil 2",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "NDH",
            "name": "Eurocopter (Aerospatiale) SA365C / SA365N Dauphin 2",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "PA1",
            "name": "Piper light aircraft - single piston engine",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PA2",
            "name": "Piper light aircraft - twin piston engines",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PAG",
            "name": "Piper light aircraft",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PAT",
            "name": "Piper light aircraft - twin turboprop engines",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PL2",
            "name": "Pilatus PC-12",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PL6",
            "name": "Pilatus PC-6 Turbo Porter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "PN6",
            "name": "Partenavia P.68",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "RFS",
            "name": "Road Feeder Service - Cargo Truck",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "S20",
            "name": "Saab 2000",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "S58",
            "name": "Sikorsky S-58T",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "S61",
            "name": "Sikorsky S-61",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "S76",
            "name": "Sikorsky S-76",
            "aircraft_type": "E"
        },
        {
            "iata_aircraft": "SF3",
            "name": "Saab SF340",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SFB",
            "name": "Saab SF340B",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SFF",
            "name": "Saab SF340 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SH3",
            "name": "Shorts SD.330",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SH6",
            "name": "Shorts SD.360",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SHB",
            "name": "Shorts SC-5 Belfast",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SHS",
            "name": "Shorts SC-7 Skyvan",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "SSC",
            "name": "Aerospatiale/BAC Concorde",
            "aircraft_type": "H"
        },
        {
            "iata_aircraft": "SU1",
            "name": "Sukhoi Superjet 100",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SU7",
            "name": "Sukhoi Superjet 100-75",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SU9",
            "name": "Sukhoi Superjet 100-95",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SWM",
            "name": "Fairchild (Swearingen) SA26 / SA226 / SA227 Metro / Merlin / Expediter",
            "aircraft_type": "L"
        },
        {
            "iata_aircraft": "T20",
            "name": "Tupolev Tu-204 / Tu-214",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "T2F",
            "name": "Tupolev Tu-204 Freighter",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "TRN",
            "name": "Train",
            "aircraft_type": None
        },
        {
            "iata_aircraft": "TU3",
            "name": "Tupolev Tu134",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "TU5",
            "name": "Tupolev Tu154",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "VCV",
            "name": "Vickers Viscount",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "WWP",
            "name": "Israel Aircraft Industries 1124 Westwind",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "YK2",
            "name": "Yakovlev Yak 42",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "YK4",
            "name": "Yakovlev Yak 40",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "YN2",
            "name": "Harbin Yunshuji Y12",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "YN7",
            "name": "Xian Yunshuji Y7",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "YS1",
            "name": "NAMC YS-11",
            "aircraft_type": "M"
        },
        {
            "iata_aircraft": "SF34",
            "name": "Saab SF340",
            "aircraft_type": "M"
        }
    ]