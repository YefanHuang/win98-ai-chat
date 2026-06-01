unit MainForm;

interface

uses
  Windows, Messages, SysUtils, Variants, Classes, Graphics, Controls, Forms,
  Dialogs, StdCtrls, ExtCtrls, ComObj, WinInet;

type
  TForm1 = class(TForm)
    pnlTop: TPanel;
    lblProxy: TLabel;
    edtProxyURL: TEdit;
    pnlBottom: TPanel;
    edtInput: TEdit;
    btnSend: TButton;
    mmoChat: TMemo;
    Image1: TImage;
    procedure btnSendClick(Sender: TObject);
    procedure FormCreate(Sender: TObject);
  private
    { Private declarations }
    procedure SendRequest(const URL, Prompt: string);
  public
    { Public declarations }
  end;

var
  Form1: TForm1;

implementation

{$R *.dfm}

procedure ParseURL(const URL: string; var Host, Path: string; var Port: Integer);
var
  S: string;
  P: Integer;
begin
  Host := '';
  Path := '/';
  Port := 80;
  
  S := URL;
  if Pos('http://', LowerCase(S)) = 1 then
    Delete(S, 1, 7);
    
  P := Pos('/', S);
  if P > 0 then
  begin
    Path := Copy(S, P, Length(S) - P + 1);
    Host := Copy(S, 1, P - 1);
  end
  else
    Host := S;
    
  P := Pos(':', Host);
  if P > 0 then
  begin
    Port := StrToIntDef(Copy(Host, P + 1, Length(Host) - P), 80);
    Host := Copy(Host, 1, P - 1);
  end;
end;

function WinINetPost(const URL, PostData: string; var Response: string): Boolean;
var
  hSession, hConnect, hRequest: HINTERNET;
  Host, Path: string;
  Port: Integer;
  Headers: string;
  Buffer: array[0..4095] of Char;
  BytesRead: DWORD;
  Chunk: string;
begin
  Result := False;
  Response := '';
  ParseURL(URL, Host, Path, Port);
  
  hSession := InternetOpen('DelphiAIChat', INTERNET_OPEN_TYPE_PRECONFIG, nil, nil, 0);
  if hSession <> nil then
  begin
    try
      hConnect := InternetConnect(hSession, PChar(Host), Port, nil, nil, INTERNET_SERVICE_HTTP, 0, 0);
      if hConnect <> nil then
      begin
        try
          hRequest := HttpOpenRequest(hConnect, 'POST', PChar(Path), nil, nil, nil, INTERNET_FLAG_RELOAD or INTERNET_FLAG_NO_CACHE_WRITE, 0);
          if hRequest <> nil then
          begin
            try
              Headers := 'Content-Type: application/json; charset=utf-8' + #13#10;
              if HttpSendRequest(hRequest, PChar(Headers), Length(Headers), PChar(PostData), Length(PostData)) then
              begin
                Result := True;
                while InternetReadFile(hRequest, @Buffer, SizeOf(Buffer) - 1, BytesRead) and (BytesRead > 0) do
                begin
                  Buffer[BytesRead] := #0;
                  Chunk := StrPas(Buffer);
                  Response := Response + Chunk;
                end;
              end;
            finally
              InternetCloseHandle(hRequest);
            end;
          end;
        finally
          InternetCloseHandle(hConnect);
        end;
      end;
    finally
      InternetCloseHandle(hSession);
    end;
  end;
end;

procedure TForm1.FormCreate(Sender: TObject);
begin
  if FileExists(ExtractFilePath(Application.ExeName) + 'bg.bmp') then
  begin
    Image1.Picture.LoadFromFile(ExtractFilePath(Application.ExeName) + 'bg.bmp');
    Image1.SendToBack;
  end;

  // Set default IP to the VMware gateway IP 172.16.144.1
  // The user can edit this directly in the TextBox on Windows 98.
  edtProxyURL.Text := 'http://172.16.144.1:8000/chat';
  
  mmoChat.Lines.Clear;
  mmoChat.Lines.Add('* 欢迎来到 1998 年的夏天 *');
  mmoChat.Lines.Add('');
  mmoChat.Lines.Add('那时候，窗外的知了叫个不停，刚切开的西瓜在瓷碗里散发着甜气。');
  mmoChat.Lines.Add('大头显示器发出微微的电磁声，白色纱窗被微风轻轻吹起。');
  mmoChat.Lines.Add('在这个安静的午后，你悄悄拉开了时空的缝隙--');
  mmoChat.Lines.Add('这个小小的复古窗口，就是一台连接着未来的时光机。');
  mmoChat.Lines.Add('');
  mmoChat.Lines.Add('这里没有冰冷的系统补丁，没有烦人的错误代码。');
  mmoChat.Lines.Add('只要你敲下键盘，未来的 AI 就会在温暖的屏幕里，');
  mmoChat.Lines.Add('一字一句地温柔回应你：');
  mmoChat.Lines.Add('“你好，来自过去的小小冒险家。欢迎回到你最爱的梦境。”');
  mmoChat.Lines.Add('');
end;

procedure TForm1.SendRequest(const URL, Prompt: string);
var
  ResponseText: string;
  PostData: string;
  Success: Boolean;
begin
  // Set cursor to hourglass to show activity
  Screen.Cursor := crHourGlass;
  btnSend.Enabled := False;
  mmoChat.Lines.Add('User: ' + Prompt);
  mmoChat.Lines.Add('AI: Thinking...');
  
  // Yield execution to redraw the UI immediately
  Application.ProcessMessages;

  try
    try
      // Construct a simple JSON payload
      PostData := '{"prompt": "' + Prompt + '"}';
      
      // Call our low-level WinInet C-API HTTP POST (completely bypasses MSXML DLL errors!)
      Success := WinINetPost(URL, PostData, ResponseText);
      
      if Success then
      begin
        // Remove the "Thinking..." line and add the AI's answer
        mmoChat.Lines.Delete(mmoChat.Lines.Count - 1);
        mmoChat.Lines.Add('AI: ' + ResponseText);
        mmoChat.Lines.Add('');
      end
      else
      begin
        raise Exception.Create('WinINet 发送数据失败，请确认中转代理服务处于开启状态。');
      end;
    except
      on E: Exception do
      begin
        mmoChat.Lines.Delete(mmoChat.Lines.Count - 1);
        mmoChat.Lines.Add('Error: Could not connect to host proxy.');
        mmoChat.Lines.Add('Details: ' + E.Message);
        mmoChat.Lines.Add('');
      end;
    end;
  finally
    // Restore default cursor and enable button
    Screen.Cursor := crDefault;
    btnSend.Enabled := True;
    edtInput.Text := '';
    edtInput.SetFocus;
  end;
end;

procedure TForm1.btnSendClick(Sender: TObject);
var
  Prompt: string;
begin
  Prompt := Trim(edtInput.Text);
  if Prompt <> '' then
  begin
    SendRequest(edtProxyURL.Text, Prompt);
  end;
end;

end.
