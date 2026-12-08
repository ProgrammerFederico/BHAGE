phage_metadata = {
    "subtype": "host|country",
    "subname": "Bacillus|"
}
print("Original metadata:", phage_metadata)

sub_keys = (phage_metadata.get("subtype") or "").split("|")
sub_vals = (phage_metadata.get("subname") or "").split("|")

print("Keys:", sub_keys)
print("Values:", sub_vals)

if len(sub_vals) == len(sub_keys) and all(sub_keys):
    phage_metadata.update(zip(sub_keys, sub_vals))
    print("PASS: Metadata pairing accepted")
else:
    print("WARNING: Invalid metadata structure")

phage_host = phage_metadata.get("host") or None

print("Final metadata:", phage_metadata)
print("Extracted host:", phage_host)