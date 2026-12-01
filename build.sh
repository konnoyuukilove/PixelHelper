#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p toolchain build signing
PYTHONPATH=toolchain/python python -c "import dnfile, dncil" >/dev/null 2>&1 || python -m pip install --target toolchain/python dnfile dncil
[ -f toolchain/ecj.jar ] || curl -fL https://repo.maven.apache.org/maven2/org/eclipse/jdt/ecj/3.37.0/ecj-3.37.0.jar -o toolchain/ecj.jar
[ -f toolchain/android35.jar ] || curl -fL https://raw.githubusercontent.com/Reginer/aosp-android-jar/main/android-35/android.jar -o toolchain/android35.jar
if [ ! -f toolchain/sdk/android-15/aapt ]; then
 curl -fL https://dl.google.com/android/repository/build-tools_r35_linux.zip -o toolchain/build-tools.zip
 unzip -q toolchain/build-tools.zip -d toolchain/sdk
fi
chmod +x toolchain/sdk/android-15/aapt toolchain/sdk/android-15/zipalign
gcc -shared -fPIC -O2 tools/xxtea.c -o build/xxtea.so
python tools/decode_original.py
python tools/build_runtime.py
python tools/sync_hashes.py
java -jar toolchain/ecj.jar -1.8 -proc:none -nowarn -classpath toolchain/android35.jar -d build/v107classes src/com/yuuki/egskip/*.java
java -cp toolchain/sdk/android-15/lib/d8.jar com.android.tools.r8.D8 --min-api 23 --lib toolchain/android35.jar --output build build/v107classes/com/yuuki/egskip/*.class
python tools/bundle_sources.py
toolchain/sdk/android-15/aapt package -f -M AndroidManifest.xml -S res -I toolchain/android35.jar -A assets -F build/unsigned-v107.apk
python -c "import zipfile; z=zipfile.ZipFile('build/unsigned-v107.apk','a',zipfile.ZIP_DEFLATED); z.write('build/classes.dex','classes.dex'); z.close()"
toolchain/sdk/android-15/zipalign -f -p 4 build/unsigned-v107.apk build/aligned-v107.apk
# Keep this key; a replacement key cannot update existing installations.
[ -f signing/egskip-v09.p12 ] || keytool -genkeypair -keystore signing/egskip-v09.p12 -storetype PKCS12 -alias egskip -keyalg RSA -keysize 2048 -validity 36500 -storepass egskip-local-test -keypass egskip-local-test -dname 'CN=Pixel Animation Helper Maintained Test'
java -jar toolchain/sdk/android-15/lib/apksigner.jar sign --ks signing/egskip-v09.p12 --ks-key-alias egskip --ks-pass pass:egskip-local-test --key-pass pass:egskip-local-test --out build/final107-signed.apk build/aligned-v107.apk
java -jar toolchain/sdk/android-15/lib/apksigner.jar verify --verbose build/final107-signed.apk
cp build/final107-signed.apk PixelHelper_1.07.apk.tmp
mv PixelHelper_1.07.apk.tmp PixelHelper_1.07.apk

python tools/check_crypto61.py
