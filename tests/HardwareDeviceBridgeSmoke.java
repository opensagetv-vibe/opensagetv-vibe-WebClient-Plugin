package org.opensagetv.webplayer;

public final class HardwareDeviceBridgeSmoke {
    static void check(String expected,String actual){if(!expected.equals(actual))throw new AssertionError(actual);}
    public static void main(String[] args){
        if(HardwareDeviceBridge.ownedDecode(()->"false"))throw new AssertionError("explicit decode Off ignored");
        for(String value:new String[]{"true",null,"unknown"})if(!HardwareDeviceBridge.ownedDecode(()->value))throw new AssertionError("decode default changed");
        if(!HardwareDeviceBridge.ownedDecode(()->{throw new NoSuchMethodError();}))throw new AssertionError("old provider default changed");
        check("/dev/dri/renderD129",HardwareDeviceBridge.choose(null,()->"/dev/dri/renderD129"));
        check("/dev/dri/by-path/admin-selected",HardwareDeviceBridge.choose("/dev/dri/by-path/admin-selected",()->{throw new AssertionError("override must not query provider");}));
        for(String invalid:new String[]{"/dev/sda","/dev/dri/../sda","/dev/dri/renderD127","/dev/dri/renderD256","/dev/dri/renderD129\n"})
            check("/dev/dri/renderD128",HardwareDeviceBridge.choose(null,()->invalid));
        check("/dev/dri/renderD128",HardwareDeviceBridge.choose(null,()->{throw new ClassNotFoundException();}));
        check("/dev/dri/renderD128",HardwareDeviceBridge.choose(null,()->{throw new NoSuchMethodError();}));
        System.out.println("PASS shared GPU device selection, old/missing provider, malformed value and explicit override");
    }
}
