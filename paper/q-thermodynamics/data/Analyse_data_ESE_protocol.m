%This programm uses the 1000 files of acquisition to compute the variance
%evolution of the particle during the protocol. 
clear all
close all

directory='your_directory'; %working directory
fec=50e3; % Rate
Ampx=1.15e-06;  %calibrated value that fives the conversion between meters and Volt from the photodiode (not used if renormalization)
NFFT=1000000;  %Number of FFT points

first_file=1;%first file number
totfiles=1000;%total number of files

NP=0.1*fec; % Number of point of an half period
ncomm=45; % Number of protocol in a file 
fluc=zeros(2*NP+1,totfiles*ncomm); %matrix that will store the position of the particle during each protocol. 
ntot=0;


moy=0; %to delete the drift in temperature   
occur=0;

for num=1:totfiles; %loop on the files
moy=moy+1;
num_fichier=first_file-1+num;
[ directory int2str(num_fichier)]
load([ directory int2str(num_fichier)] ) %loads the file
fec=strsplit(header,'Rate'); %loads the Rate
fec=fec(2);
fec=str2double(strtok(fec));

%loads the data from the four quadrant of the photodiode
sb_a= data(1:5:end);  %left up quadrant
sb_b= data(2:5:end);  %right up quadrant
sb_c= data(3:5:end);  %left bottom quadrant
sb_d= data(4:5:end);  %right bottom quadrant

som=(sb_a+sb_b+sb_c+sb_d); %sum of light intensity

sb_x=(sb_a+sb_b-sb_c-sb_d)./som; % x position 
sb_y=(sb_a+sb_d-sb_b-sb_c)./som; % y position

sbf_x=detrend(sb_x);
sbf_y=detrend(sb_y);
Vd=data(5:5:end); %the 5th entry gives the voltage that pilotes the laser intensity (through the AOD)
t=(1:length(Vd))/fec; %time array

% finds the starting point of each protocol (to fix by hand thanks to figure 11)
JVd=find(Vd>7.3); %ESE threshold to fix by hand
JP=find(diff(t(JVd))>0.045);% ESE
JVd0=JVd(JP(2:end))-75;%ESE delay to fix by hand
   
figure(11);clf;plot(t,Vd);hold on;plot(t(JVd),Vd(JVd),'.');
figure(11);plot(t(JVd0(2:end)),Vd(JVd0(2:end)),'r*');

%fills the fluc matrix of the position of the particle during each protocol
for ji=1:ncomm
    ji1=ji+1;
    JT=(JVd0(ji1)-NP:JVd0(ji1)+NP);
    fluc(:,ji+(num-1)*ncomm)=sbf_x(JT);
end

 if moy==100 %remove the temperature drift every 100 files
     occur=occur+1;
     sig=var(fluc(100*occur+moy-99:100*occur+moy,:))
     palier=mean(sig(3000:4900)); %final variance in order to normalize
     sig2_drift=(sig/palier+sig2_drift)/occur; %mean of the corrected variances
     moy=0;
 end

end
%plot the protocol profile
figure(12);plot(t(JT)-t(JVd0(ji1)),Vd(JT));set(gca,'FontSize',25);xlabel('$t$(s)','interpreter','latex');ylabel('$U$(V)','interpreter','latex');hold on;

DT=t(JT)-t(JVd0(ji1));
sig2=var(fluc');% %array that contains the variance during the protocol
sig2_tem=sig2*num*ncomm; %for error computation

sig2_norm=sig2/mean(sig2(3000:4900)); %normalized variance
sig2_tem_norm=sig2_norm*num*ncomm; %for error computation

sig2_tem_drift=sig2_tem_drift*num*ncomm;

%errors array : 
err_sig2=sqrt(2.*sig2_tem/ntot^2)*Ampx*1e9;
err_sig2_norm=sqrt(2.*sig2_tem_norm/ntot^2);
err_sig2_drift=sqrt(2.*sig2_tem_drift/ntot^2);

%plots
figure(14);clf;plot(DT,sqrt(sig2)*Ampx*1e9,'-b');hold on;Ampx;grid on;set(gca,'FontSize',25);xlabel('$t$(s)','interpreter','latex');ylabel('$\sigma$(nm)','interpreter','latex')
figure(14);hold on;errorbar(DT(1:200:end),sqrt(sig2_tem(1:200:end)/ntot),err_sig2(1:200:end),'*k');

figure(3);plot(DT,sqrt(sig2_norm),'-r');grid on;set(gca,'FontSize',25);xlabel('$t$(s)','interpreter','latex');ylabel('$\sigma$(nm)','interpreter','latex')
figure(3);hold on;errorbar(DT(1:200:end),sqrt(sig2_tem_norm(1:200:end)/ntot),err_sig2_norm(1:200:end),'*k');

figure(5);plot(DT,sqrt(sig2_drift),'-g');grid on;set(gca,'FontSize',25);xlabel('$t$(s)','interpreter','latex');ylabel('$\sigma$(nm)','interpreter','latex')
figure(5);hold on;errorbar(DT(1:200:end),sqrt(sig2_tem_drift(1:200:end)/ntot),err_sig2_drift(1:200:end),'*k');

