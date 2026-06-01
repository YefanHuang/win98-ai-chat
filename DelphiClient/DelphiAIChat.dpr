program DelphiAIChat;

uses
  Forms,
  MainForm in 'MainForm.pas' {Form1};

{$R *.res}

begin
  Application.Initialize;
  Application.Title := 'Windows 98 Delphi 7 AI Chat';
  Application.CreateForm(TForm1, Form1);
  Application.Run;
end.
