; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{B709A482-CC80-51DC-9824-EAA7887EA7B4}
AppName=LED War
AppVersion={#AppVersion}
AppVerName=LED War {#AppVersion}
DefaultDirName={autopf}\LED War
DefaultGroupName=LED War
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDWarSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDWar.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDWar\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED War"; Filename: "{app}\LEDWar.exe"
Name: "{autodesktop}\LED War"; Filename: "{app}\LEDWar.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDWar.exe"; Description: "&Play LED War now"; Flags: nowait postinstall skipifsilent
