#
#!/bin/bash

API_KEY="sk_123456"

rm -f $FILES

trap "rm -rf $TMP_DIR" EXIT:

