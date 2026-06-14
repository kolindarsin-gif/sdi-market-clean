import os
import sys
from pathlib import Path
import django

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.core.files import File
from django.core.exceptions import ValidationError
from app_installer.models import APKVersion


def usage():
    print('Usage: python upload_real_apk.py <path-to-apk> [version_number] [--min-android=X] [--release-notes="..."] [--active]')
    print('Example: python upload_real_apk.py /tmp/app-release.apk 2.0.0 --min-android=8.0 --release-notes="Production APK" --active')


def parse_args():
    args = sys.argv[1:]
    if not args:
        usage()
        sys.exit(1)

    source = Path(args[0])
    version = None
    min_android = '6.0'
    release_notes = 'APK importé manuellement'
    active = False

    remaining = args[1:]
    for token in remaining:
        if token.startswith('--min-android='):
            min_android = token.split('=', 1)[1]
        elif token.startswith('--release-notes='):
            release_notes = token.split('=', 1)[1]
        elif token == '--active':
            active = True
        elif token.startswith('--'):
            print('Unknown option:', token)
            usage()
            sys.exit(1)
        elif version is None:
            version = token
        else:
            print('Too many arguments')
            usage()
            sys.exit(1)

    if version is None:
        version = source.stem

    return source, version, min_android, release_notes, active


def main():
    source, version, min_android, release_notes, active = parse_args()

    if not source.exists() or not source.is_file():
        print('APK source file not found:', source)
        sys.exit(1)

    if source.suffix.lower() != '.apk':
        print('Warning: source file does not end with .apk')

    with source.open('rb') as f:
        apk_file = File(f)
        apk_obj, created = APKVersion.objects.get_or_create(
            version_number=version,
            defaults={
                'release_notes': release_notes,
                'min_android_version': min_android,
                'is_active': active,
            }
        )
        apk_obj.release_notes = release_notes
        apk_obj.min_android_version = min_android
        apk_obj.is_active = active
        apk_obj.apk_file.save(source.name, apk_file, save=False)
        try:
            apk_obj.full_clean()
        except ValidationError as exc:
            print('Validation error:', exc)
            sys.exit(1)
        apk_obj.save()

    if active:
        APKVersion.objects.exclude(id=apk_obj.id).update(is_active=False)

    print('APK uploaded successfully:')
    print('  version:', apk_obj.version_number)
    print('  file:', apk_obj.apk_file.name)
    print('  min_android_version:', apk_obj.min_android_version)
    print('  release_notes:', apk_obj.release_notes)
    print('  is_active:', apk_obj.is_active)
    print('  url:', apk_obj.apk_file.url)


if __name__ == '__main__':
    main()
