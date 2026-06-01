object Form1: TForm1
  Left = 192
  Top = 107
  Width = 640
  Height = 480
  Caption = 'Win98 Native Delphi7 AI Chat Client'
  Color = clBtnFace
  Font.Charset = GB2312_CHARSET
  Font.Color = clWindowText
  Font.Height = -12
  Font.Name = '·ÂËÎ'
  Font.Style = []
  OldCreateOrder = False
  OnCreate = FormCreate
  PixelsPerInch = 96
  TextHeight = 13
  object pnlTop: TPanel
    Left = 0
    Top = 0
    Width = 632
    Height = 41
    Align = alTop
    BevelOuter = bvNone
    TabOrder = 0
    object lblProxy: TLabel
      Left = 16
      Top = 14
      Width = 90
      Height = 13
      Caption = 'Proxy Server URL:'
    end
    object edtProxyURL: TEdit
      Left = 112
      Top = 10
      Width = 505
      Height = 21
      TabOrder = 0
      Text = 'http://192.168.1.50:8000/chat'
    end
  end
  object pnlBottom: TPanel
    Left = 0
    Top = 405
    Width = 632
    Height = 41
    Align = alBottom
    BevelOuter = bvNone
    TabOrder = 1
    object edtInput: TEdit
      Left = 16
      Top = 10
      Width = 505
      Height = 21
      TabOrder = 0
    end
    object btnSend: TButton
      Left = 536
      Top = 8
      Width = 81
      Height = 25
      Caption = 'Send'
      Default = True
      TabOrder = 1
      OnClick = btnSendClick
    end
  end
  object Image1: TImage
    Left = 0
    Top = 41
    Width = 632
    Height = 364
    Align = alClient
  end
  object mmoChat: TMemo
    Left = 32
    Top = 73
    Width = 568
    Height = 300
    Color = clNavy
    Font.Charset = GB2312_CHARSET
    Font.Color = clWhite
    Font.Height = -14
    Font.Name = '·ÂËÎ'
    Font.Style = [fsBold]
    ParentFont = False
    ScrollBars = ssVertical
    TabOrder = 2
  end
end
