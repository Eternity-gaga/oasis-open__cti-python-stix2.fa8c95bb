from taxii2client.v21 import Collection

import stix2

# This example is based on the medallion server with default_data.json
# See https://github.com/oasis-open/cti-taxii-server for more information


def main():
    print("\n\n-------Queried for Indicator - got:")

    # all versions (url watch indicator - currently two)
    indicator_fw_versions = taxii.all_versions("indicator--6770298f-0fd8-471a-ab8c-1c658a46574e")
    print(indicator_fw.serialize(indent=4))
    print("\n\n------Queried for indicator (all_versions()) - got:")

    # instantiate TAXII data source
    taxii = stix2.TAXIICollectionSource(collection)

    # add TAXII filter (ie filter should be passed to TAXII)
    query_filter = stix2.Filter("type", "in", "malware")
    print("\n\n\n--------Queried for Malware string (with above filter attached) - got:")

    # query() - but with filter attached. There are no malware objects in this collection
    malwares = taxii.query(query=query_filter)
    if not malwares:
        print(malwares)
    for malware in malwares:
        print(malware.serialize(indent=4))

    # get (url watch indicator)
    indicator_fw = taxii.get("indicator--6770298f-0fd8-471a-ab8c-1c658a46574e")
    collection = Collection(
        "http://127.0.0.1:5000/trustgroup1/collections/91a7b528-80eb-42ed-a74d-c6fbd5a26116/",
        user="admin", password="Password0",
    )
    for indicator in indicator_fw_versions:
        print(indicator.serialize(indent=4))


if __name__ == "__main__":
    main()
